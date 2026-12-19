# IBERFIT — EXCELENCIA VISUAL 360 · revisión local

Base: EXCELENCIA COMPOSITIVA, SHA-256 del ZIP: 769973f1f188e9145bea05dd440f53655a60cd02fb48924dd8e9536a45065e7c

## Investigación y criterios
- NN/g: escala, jerarquía, equilibrio, contraste y agrupación: https://www.nngroup.com/articles/principles-visual-design/
- W3C, WCAG 2.2 SC 1.4.3: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Rapha, referencia editorial contemporánea (no prueba de conversión): https://www.rapha.cc/us/en/journal?type=story

## Hallazgo crítico
La edición anterior no había sido validada en navegador. Su capa adicional de CSS empeoraba las modalidades (texto sobre fondos incompatibles, posición del contenido) y fragmentaba el hero con un panel. Se retiró dicha capa y se recuperaron los estilos de ATMÓSFERA para esos elementos, manteniendo el contenido acumulado. El resto se ajustó de forma selectiva: escala y ritmo de la historia, encuadre del método, dossier IRI, profundidad de tecnología, espacios de contacto y refinamientos localizados en páginas secundarias. No se modifican tarifas, condiciones, imágenes, HTML ni JS.

## Pruebas
- 128 combinaciones de 16 páginas × 8 anchos (320, 360, 390, 680, 768, 1024, 1440, 1920). Sin desbordamientos ni imágenes rotas observados.
- 64 combinaciones de espaciado ampliado. Sin desbordamientos.
- 26 muestras de contraste: percentil 5 supera umbral aplicable en todas. No certifica WCAG global.
- 5 pruebas funcionales locales: menú/Escape, FAQ, reseña manual, preparación WhatsApp y retroceso del orientador.
- 16 HTML idénticos a la base. Solo home.css y secondary.css cambian entre archivos del producto.
- Capturas Chromium con recursos locales incrustados y movimiento reducido. En capturas de secciones se ocultan temporalmente los controles fijos para documentar todo el bloque; las capturas de apertura conservan los controles.

## Límites y decisiones
Se ha preferido retirar las superposiciones no fiables y conservar las composiciones anteriores en vez de insistir en una supuesta mejora artística. No se han comprobado navegación HTTP E2E, carga de fuentes definitivas, dispositivos físicos, contraste exhaustivo ni conversión. Fotos y escena de tecnología provisionales, no captura real de la aplicación. Sin publicación, sin modificación del repo remoto ni producción. No constituye un acabado final certificado.
