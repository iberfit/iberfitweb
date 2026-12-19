# IBERFIT — ORIGEN EDITORIAL
17 de diciembre de 2026 · Prototipo local, no publicado.

Base exacta: RELATO EDITORIAL, SHA-256 25f5859f469a4a7774eaad2243055baa2fe519f64d15d14e42eb0ce13b082ae4. Los 23 elementos del manifiesto de traspaso coinciden. El prompt adjunto coincide con el incluido en el paquete.

## Decisiones de esta edición
- Titular editorial: «El criterio tiene una historia». Se reemplaza la cronología dominante por apertura, dos momentos de aprendizaje y experiencia, y llegada a Chile. Se conserva la ruta España–Alemania–España–Chile, así como el nombre completo de la titulación y universidad. No se añaden hechos biográficos ni homologaciones.
- Portada: composición a dos columnas equilibradas, jerarquía serif/cursiva y credenciales de tamaño legible. Historia independiente: apertura verde, cuerpo de papel cálido, composición variable y aplicación práctica actual. No se añaden fotos ni se alteran las provisionales.
- Archivos de producto modificados: index.html, sobre-iberfit.html, assets/home.css, assets/secondary.css. Sustitución de las reglas específicas del relato, no reconstrucción global. El resto de index.html es idéntico byte a byte; 14 páginas HTML y todos los scripts e imágenes son idénticos. Destinos y multiplicidades de enlaces, imágenes y scripts coinciden por página.

## QA efectivo
112 renders (16 × 320, 390, 680, 768, 1024, 1440, 1920 px) con recursos locales incorporados al HTML de prueba: 0 desbordamientos, 0 imágenes rotas, 0 errores JS observados. 8 pruebas de espaciado aumentado sin overflow. Menú móvil/Escape, control manual de reseñas, FAQ y orientación con revisión y regreso sin envío aprobados. Destinos internos y fragmentos presentes. Capturas de Chromium revisadas visualmente a 390/1440 px. El dock fijo puede aparecer superpuesto en capturas de elementos altos; las capturas no representan una sola ventana de desplazamiento continuo.

## Límites y siguientes gates
El navegador bloqueó localhost (ERR_BLOCKED_BY_ADMINISTRATOR), por lo que no se certifica navegación E2E. Se utilizó set_content con imágenes, CSS y JS incorporados para renderizado y pruebas aisladas. Google Fonts no resuelve DNS en este entorno; se probó con fuentes de respaldo, no con Newsreader e Instrument Sans reales. Pendiente verificar autoplay, swipe, navegadores/dispositivos físicos, WCAG completa, recursos externos, Core Web Vitals, SEO, analítica/consentimiento, paridad inglés/legal, y contraste sobre fotografía definitiva. No se comprobó el HEAD del repo ni se contrastó la web publicada en esta edición: se trabajó exclusivamente sobre el ZIP autorizado. No se publicaron cambios. Se conserva noindex,nofollow y los avisos de laboratorio. La prioridad siguiente es edición artística y verbal transversal, luego tipografía efectiva y paridad, manteniendo fotografía y capturas auténticas para el final.

El JSON QA_ORIGEN registra resultados y hashes. Los informes QA históricos no son evidencia de esta edición.
