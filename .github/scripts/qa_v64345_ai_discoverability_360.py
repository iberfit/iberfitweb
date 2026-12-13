#!/usr/bin/env python3
"""V6.43.45: certify provider-agnostic AI discovery, entity truth and citation policy."""
from __future__ import annotations

import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path("candidate/v628")
BASELINE = "7a4364bc2676e601657cc05f76518b3688aba1b4"
ORG_ID = "https://iberfit.cl/#organization"
SAME_AS = [
    "https://www.instagram.com/iberfit.cl/",
    "https://www.facebook.com/884460634760005",
]
ES_OLD = '"description":"Entrenamiento personal con criterio: diagnóstico, planificación, control y seguimiento.","areaServed":'
EN_OLD = '"description":"Personal training guided by assessment, planning, monitoring and ongoing review.","areaServed":'
ES_DESC = "Servicio de entrenamiento personal con base en Santiago de Chile, con modalidades presencial, híbrida y online, basado en evaluación, planificación, control y seguimiento."
EN_DESC = "Personal training service based in Santiago, Chile, with in-person, hybrid and online formats guided by assessment, planning, monitoring and ongoing review."


def transform_page(html: str, path: str) -> str:
    is_en = path.startswith("en/") or "/en/" in path
    old = EN_OLD if is_en else ES_OLD
    desc = EN_DESC if is_en else ES_DESC
    new = '"description":' + json.dumps(desc, ensure_ascii=False, separators=(",", ":")) + ',"sameAs":' + json.dumps(SAME_AS, ensure_ascii=False, separators=(",", ":")) + ',"areaServed":'
    assert html.count(old) == 1, (path, "unexpected Organization baseline")
    out = html.replace(old, new)
    assert out != html
    return out


def schema_nodes(html: str) -> list[dict]:
    nodes: list[dict] = []
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    assert blocks
    for block in blocks:
        data = json.loads(block)
        if isinstance(data, dict) and isinstance(data.get("@graph"), list):
            nodes.extend(data["@graph"])
        else:
            nodes.append(data)
    return [n for n in nodes if isinstance(n, dict)]


def main() -> None:
    assert (ROOT / "VERSION").read_text().strip() == "6.43.45"
    urls = [x.text for x in ET.parse(ROOT / "sitemap.xml").findall("{*}url/{*}loc")]
    assert len(urls) == len(set(urls)) == 32

    # Preserve the complete Signature 2027 public surface from the certified
    # 6.43.44 source. Only the 32 canonical HTML entity graphs and the exact
    # discovery-control files below may change in this release.
    canonical_rel = []
    for url in urls:
        path = urlsplit(url).path
        canonical_rel.append("index.html" if path == "/" else path.lstrip("/") + "index.html")
    allowed_public = {str(ROOT / rel) for rel in canonical_rel} | {
        str(ROOT / name) for name in (
            "VERSION", "CHANGELOG.md", "_headers", "robots.txt", "llms.txt", "sitemap.xml"
        )
    }
    changed_public = set(subprocess.check_output(
        ["git", "diff", "--name-only", BASELINE, "HEAD", "--", str(ROOT)], text=True
    ).splitlines())
    assert changed_public == allowed_public, (
        "public scope drift", changed_public - allowed_public, allowed_public - changed_public
    )
    signature = __import__("runpy").run_path(".github/scripts/qa_identity_signature_2027.py")
    signature["verify_assets"]()

    for url in urls:
        path = urlsplit(url).path
        rel = "index.html" if path == "/" else path.lstrip("/") + "index.html"
        current = (ROOT / rel).read_text(encoding="utf-8")
        baseline = subprocess.check_output(
            ["git", "show", f"{BASELINE}:{(ROOT / rel).as_posix()}"], text=True
        )
        assert current == transform_page(baseline, rel), ("unapproved HTML drift", rel)

        nodes = schema_nodes(current)
        orgs = [n for n in nodes if n.get("@id") == ORG_ID and n.get("@type") == "Organization"]
        assert len(orgs) == 1, (rel, "Organization cardinality")
        org = orgs[0]
        assert org.get("name") == "IBERFIT"
        assert org.get("url") == "https://iberfit.cl"
        assert org.get("sameAs") == SAME_AS
        assert org.get("description") == (EN_DESC if rel.startswith("en/") else ES_DESC)
        for forbidden in ("legalName", "taxID", "vatID", "leiCode", "address"):
            assert forbidden not in org, (rel, "invented legal/location field", forbidden)
        for service in [n for n in nodes if n.get("@type") == "Service"]:
            provider = service.get("provider")
            if provider is not None:
                assert provider == {"@id": ORG_ID}, (rel, service.get("@id"), provider)

    sitemap = (ROOT / "sitemap.xml").read_text()
    assert sitemap.count("<lastmod>2026-12-13</lastmod>") == 32

    robots = (ROOT / "robots.txt").read_text()
    for agent in (
        "OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User",
        "PerplexityBot", "Perplexity-User", "Googlebot", "Bingbot", "Applebot",
    ):
        assert f"User-agent: {agent}\nAllow: /" in robots, agent
    assert "User-agent: GPTBot" not in robots
    assert "User-agent: ClaudeBot" not in robots
    assert "Sitemap: https://iberfit.cl/sitemap.xml" in robots

    headers = (ROOT / "_headers").read_text()
    assert "Content-Signal: search=yes, ai-input=yes, ai-train=no, use=reference" in headers

    llms = (ROOT / "llms.txt").read_text()
    for phrase in (
        "no es un requisito para comenzar a entrenar",
        "El IBERFIT descrito en este sitio es el servicio de entrenamiento personal con base en Santiago de Chile",
        "https://www.instagram.com/iberfit.cl/",
        "https://www.facebook.com/884460634760005",
        "existen dos rutas válidas",
    ):
        assert phrase in llms, phrase
    assert "la bienvenida al proceso IBERFIT" not in llms
    assert "la organización responsable del servicio" not in llms

    analytics = (ROOT / "assets/analytics-config.js").read_text()
    for category in ("chatgpt", "perplexity", "gemini", "copilot", "claude", "google", "bing"):
        assert category in analytics

    print("AI_DISCOVERABILITY_360_OK: 32 canonical pages, truthful entity graph, search/grounding access, training opt-out, citation policy")


if __name__ == "__main__":
    main()
