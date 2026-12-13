#!/usr/bin/env python3
"""Submit exact public URL changes to IndexNow after verified production deployment."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path("candidate/v628")
HOST = "iberfit.cl"
KEY = "b7a4d91f3e6c4820a5d8f1c73e9b264d"
KEY_REL = f"candidate/v628/{KEY}.txt"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True).strip()


def commit(ref: str) -> str:
    return git("rev-parse", f"{ref}^{{commit}}")


def show(ref: str, path: str) -> str:
    return subprocess.check_output(["git", "show", f"{ref}:{path}"], text=True)


class CanonicalParser(HTMLParser):
    """Read link attributes independently of their serialization order."""

    def __init__(self) -> None:
        super().__init__()
        self.urls: list[str | None] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "link":
            return
        rel = [value for name, value in attrs if name == "rel"]
        if not any("canonical" in (value or "").lower().split() for value in rel):
            return
        href = [value for name, value in attrs if name == "href"]
        if len(rel) != 1 or len(href) != 1:
            raise RuntimeError("Ambiguous canonical link attributes")
        self.urls.append(href[0])


def canonical(html: str) -> str:
    parser = CanonicalParser()
    parser.feed(html)
    parser.close()
    if len(parser.urls) != 1 or not parser.urls[0]:
        raise RuntimeError("Expected exactly one canonical iberfit.cl URL")
    url = parser.urls[0]
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.netloc != HOST or not parts.path.startswith("/") or parts.query or parts.fragment:
        raise RuntimeError(f"Invalid canonical iberfit.cl URL: {url}")
    return url


def sitemap_urls(ref: str) -> list[str]:
    xml = show(ref, str(ROOT / "sitemap.xml"))
    root = ET.fromstring(xml)
    urls = [n.text for n in root.findall("{*}url/{*}loc") if n.text]
    if len(urls) != len(set(urls)) or not urls:
        raise RuntimeError("Invalid sitemap URL set")
    for url in urls:
        parts = urlsplit(url)
        if parts.scheme != "https" or parts.netloc != HOST:
            raise RuntimeError(f"Invalid sitemap host: {url}")
    return urls


def key_existed(ref: str) -> bool:
    try:
        subprocess.check_call(
            ["git", "cat-file", "-e", f"{ref}:{KEY_REL}"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return True
    except subprocess.CalledProcessError:
        return False


def canonical_at(ref: str, path: str) -> str:
    return canonical(show(ref, path))


def urls_for_source(source: str, previous_source: str) -> tuple[list[str], bool, str]:
    source = commit(source)
    previous_source = commit(previous_source)
    if subprocess.call(
        ["git", "merge-base", "--is-ancestor", previous_source, source],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    ) != 0:
        raise RuntimeError("Previous production source is not an ancestor of new source")

    key_value = show(source, KEY_REL).strip()
    if key_value != KEY:
        raise RuntimeError("IndexNow ownership key mismatch")

    current = sitemap_urls(source)
    current_set = set(current)
    previous_urls = set(sitemap_urls(previous_source))
    bootstrap = not key_existed(previous_source)
    if bootstrap:
        return current, True, previous_source

    changed: set[str] = set()
    diff = subprocess.check_output(
        ["git", "diff", "--name-status", previous_source, source, "--", str(ROOT)],
        text=True,
    )
    for line in diff.splitlines():
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        status = parts[0]
        paths = parts[1:]

        def add_at(ref: str, path: str) -> None:
            if not path.endswith("index.html"):
                return
            try:
                url = canonical_at(ref, path)
            except subprocess.CalledProcessError:
                return
            if urlsplit(url).netloc != HOST:
                raise RuntimeError(f"Non-IBERFIT canonical in changed page: {path}")
            changed.add(url)

        if status.startswith(("R", "C")):
            if len(paths) != 2:
                raise RuntimeError(f"Unexpected rename/copy record: {line}")
            add_at(previous_source, paths[0])
            add_at(source, paths[1])
        elif status.startswith("D"):
            add_at(previous_source, paths[0])
        else:
            add_at(source, paths[-1])

    for url in changed:
        if url not in current_set and url not in previous_urls:
            raise RuntimeError(f"Changed URL is neither current nor prior canonical: {url}")
    return sorted(changed), False, previous_source


def payload_for(source: str, previous_source: str) -> tuple[dict, dict]:
    urls, bootstrap, previous_source = urls_for_source(source, previous_source)
    source = commit(source)
    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }
    meta = {
        "source": source,
        "previous_source": previous_source,
        "bootstrap": bootstrap,
        "url_count": len(urls),
    }
    return payload, meta


def write_evidence(path: Path | None, data: dict) -> None:
    if path is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def send(payload: dict, endpoint: str) -> tuple[int | None, str]:
    if not payload["urlList"]:
        return None, "no_changed_canonical_urls"
    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=body,
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "IBERFIT-IndexNow/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            return int(response.status), response.read(2048).decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return int(exc.code), exc.read(2048).decode("utf-8", "replace")
    except (urllib.error.URLError, TimeoutError) as exc:
        return -1, str(exc)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True)
    parser.add_argument("--previous-source", required=True)
    parser.add_argument("--endpoint", default=ENDPOINT)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    payload, meta = payload_for(args.source, args.previous_source)
    if args.dry_run:
        result = {"dry_run": True, **meta, "payload": payload}
        write_evidence(args.evidence, result)
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        return

    status, response = send(payload, args.endpoint)
    ok = status in (200, 202) or status is None
    evidence = {
        "endpoint": args.endpoint,
        **meta,
        "status": status,
        "ok": ok,
        "response": response[:1000],
        "urls": payload["urlList"],
    }
    write_evidence(args.evidence, evidence)

    if status in (200, 202):
        print(f"INDEXNOW_OK: {len(payload['urlList'])} URL(s), status={status}")
        return
    if status is None:
        print("INDEXNOW_NO_CHANGES")
        return
    if status in (400, 403, 422):
        raise SystemExit(f"INDEXNOW_CONTRACT_FAILURE status={status}: {response[:500]}")
    print(f"INDEXNOW_EXTERNAL_WARNING status={status}: {response[:500]}", file=sys.stderr)


if __name__ == "__main__":
    main()
