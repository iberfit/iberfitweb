# IBERFIT — COMPOSICIÓN EDITORIAL
17 de diciembre de 2026. Prototipo local, no publicado.

## Base y alcance
ORIGEN EDITORIAL, SHA-256 del ZIP: `f0d3a02afeee13aba558696feda728340d8f6dd1bf599fe2a6b4bea8b1a0e6e9`. Se conserva la edición previa. Tres archivos de producto modificados: `assets/home.css`, `assets/secondary.css`, `diagnostico-iri.html`. Ningún script, imagen, texto visible ni destino de enlace eliminado. 15 HTML idénticos byte a byte; en IRI solo cambia el orden del precio y las acciones. Todas las demás páginas retienen exactamente el mismo HTML. Se conserva noindex/nofollow.

## Decisiones
- Portada: unificar la medida editorial de historia, método y tecnología (máximo 1210 px); alinear la regla del método; cambiar el encuadre tecnológico a 5:4, con proporción de columnas 1.08/.92 y separación de temas. No se altera el contenido ni el CSS específico de hero, modalidades, historia, reseñas, FAQ o contacto. No se sustituyen recursos provisionales.
- Páginas secundarias: ajustar medida editorial, ritmo vertical y jerarquía de lectura; conservar estilos particulares y responsive. Se reemplazan declaraciones correspondientes, sin añadir una hoja de parches.
- Híbrido: dos modalidades complementarias en paralelo, con la revisión en una franja común debajo; en móvil, orden secuencial. Presencial: cobertura y lugares en dos columnas en escritorio, lista de entornos vertical; móvil en columna única. Online: continuidad temporal con línea y marcadores discretos.
- IRI: trasladar precio y carácter opcional delante del CTA, también en el orden del DOM. Separador de lectura y tamaño de la leyenda del informe conceptual mejorado. Se conserva el precio de referencia del prototipo; no se certifica su vigencia comercial.
- No cambiar la tipografía elegida; no introducir fotografías nuevas, ni identidad visual nueva, ni eliminar contenido por minimalismo.

## Pruebas ejecutadas
112 renders de 16 páginas a 320, 390, 680, 768, 1024, 1440, 1920 px; sin desbordamientos horizontales, imágenes rotas ni errores JS observados. 36 renders de espaciado aumentado sin overflow, repartidos entre nueve páginas. Destinos internos y fragmentos válidos, multiplicidades de enlaces/imagenes/scripts preservadas por página, textos preservados (multiconjunto de nodos de texto), scripts e imágenes byte a byte. Menú móvil/Escape, referencia de historia, reseñas manuales, FAQ y orientador con revisión y regreso sin enviar. Precio antes de CTA comprobado por geometría a 390 y 1440 px. Capturas en Chromium revisadas selectivamente; las capturas de elementos altos pueden reflejar artefactos de sticky/fixed, por eso se entregan principalmente páginas completas y ventanas reales.

## Límites y siguiente actuación
Chromium set_content con recursos locales incorporados y fuentes fallback. Intento de navegación interceptada por HTTPS de prueba también bloqueado por política de navegador; no constituye E2E ni verificación de HTTP real. Sin validación de Newsreader/Instrument Sans efectivas, móviles físicos, WCAG completa, analítica/consentimiento, enlaces externos, Core Web Vitals ni paridad inglés/legal. La revisión artística es selectiva, no certificación de diseño final. No se ha consultado HEAD remoto ni modificado producción. Se mantiene pendiente edición verbal transversal, fuentes efectivas, paridad funcional y acabado visual con fotografía/capturas reales. Los informes históricos no sustituyen el QA de esta edición.
