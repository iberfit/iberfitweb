# IBERFIT — Encuadre Editorial 360

## Base
Continuidad Editorial 360 (`IBERFIT_Continuidad_Editorial360.zip`, SHA-256 `334ca0615f243809b9c073b8b8dcbc65278765f3e9866f805ef2a31a6afdf462`). Trabajo local, sin GitHub ni despliegue.

## Investigación previa
- Tracksmith, *That's Running: No Days Off*: https://www.tracksmith.com/pf/journal/article/thats-running-no-days-off — referencia creativa de contraste entre intensidad y calma; no prueba de conversión.
- On, *The Rashomon effect*: https://www.on.com/en-fi/stories/the-rashomon-effect-84-hours-in-norway — referencia de narrativa deportiva a través de situaciones y escenas humanas.
- Nielsen Norman Group, https://www.nngroup.com/articles/photos-as-web-content/ y https://www.nngroup.com/articles/imagery-in-visual-design/ — imágenes informativas y coherencia visual; no confundir interés con ornamento.
- NN/g, https://www.nngroup.com/articles/text-over-images/ y https://www.nngroup.com/articles/zigzag-page-layout/ — legibilidad frente a las imágenes, mantener una jerarquía fácil de recorrer.
- web.dev, https://web.dev/learn/design/picture-element — dirección de arte adaptada al dispositivo. Aquí se adaptan recortes CSS de los mismos recursos, no se añaden fuentes de imagen distintas ni se promete una mejora de rendimiento.

## Decisiones y alcance
Solo cambia `assets/home.css`: sustitución del bloque de modalidades anterior (no acumulación de ese bloque), mayor espacio de fotografía con textos en planos independientes, escena presencial panorámica dominante y contrapesos horizontales híbrido/online con fotografías visibles. En móvil la imagen precede al texto. En tablet se utiliza una escena presencial horizontal y dos escenas secundarias. Se mantiene el ambiente verde con superficies de texto de contraste estable; no se alteran los colores de marca. El método abre el encuadre a 4:3 en escritorio con mayor ancho de imagen. Tecnología extiende el encuadre hacia la derecha hasta 40 px en escritorio ancho, sin invadir el viewport. Portada (hero), IRI, historia, contacto y reseñas no modificados deliberadamente. No se añaden imágenes, textos, scripts, fuentes ni enlaces. Las imágenes son bocetos provisionales, no fotografías acreditadas ni capturas reales de la app. La emoción/deseabilidad se persigue como objetivo artístico no medido.

## Verificaciones de esta versión
- 128 renderizados (16 HTML x 8 anchos); 9 medidas específicas de portada, 5 pruebas de espaciado ampliado de portada. Cero desbordamientos globales o imágenes rotas en estas pruebas.
- 8 anchos con comprobación geométrica de ausencia de solapamiento entre foto y texto de las modalidades; cero casos.
- 3 coincidencias de destinos y visibilidad de los enlaces de modalidad, menú/Escape y FAQ: 5 comprobaciones positivas. Archivos de destinos internos e imágenes locales: cero faltantes. No se verifican destinos externos ni el envío real.
- 16 HTML byte a byte intactos, único recurso del producto modificado home.css. Sin errores de parseo de reglas superiores CSS ni de JS observados.
- Contraste teórico en el color más claro del panel (#233b2e): blanco crema #f5f5f0 11,06:1; dorado enlace #f1d89f 8,67:1; número #e6c98e 7,55:1. No constituye auditoría completa WCAG.
- Capturas antes/después en 1440 y 390, Chromium con recursos incrustados, movimiento reducido y elementos fijos ocultos para visualizar secciones. No es navegación E2E HTTP. Comparación de la portada: dimensiones idénticas y diferencia media menor a 0,04 niveles RGB por canal en ambos tamaños, sin cambio perceptible en composición.
- La sección modalidades en escritorio pasa de 1177 a 1136 px de alto; en móvil 1960 a 2247 px (287 px adicionales, ~14,6%), intercambio deliberado por fotografías legibles y texto sin superposición. Revisar con usuarios si la extensión perjudica el recorrido. La preferencia artística no se certifica mediante pruebas geométricas.

## Pendientes
Fuentes definitivas, fotografías auténticas y capturas de app, navegación HTTP E2E, medición de rendimiento, contraste integral, dispositivos físicos y validación de percepción/negocio. No hay afirmaciones de mejora de conversión ni de certificación final. No publicado.
