# IBERFIT — Signature Typography & Authentic Experience 360

Base exacta: `IBERFIT_Masterpiece_Editorial360.zip`, SHA-256 `24d73cd3725edfb016940e8934c5ecfd7ba64f7d0680f07af1cfc8903c8a170a`. ZIP verificado y extraído sin alterar la base. Edición local; no se modificaron repositorio, producción, aplicación ni Supabase.

## Investigación y decisiones
- web.dev, https://web.dev/articles/font-best-practices y https://web.dev/learn/performance/optimize-web-fonts : carga temprana y prevención de cambios tardíos; no se ha medido CLS de red real. Se mantiene la pareja aprobada Newsreader + Instrument Sans.
- NN/g, https://www.nngroup.com/articles/photos-as-web-content/ y https://www.nngroup.com/articles/about-us-information-on-websites/ : utilizar material informativo y auténtico. No se deduce un aumento cuantitativo de conversión.

## Implementación
- En las 16 páginas, `font-preview.js` pasa del final del body a una carga asíncrona en head; las familias de respaldo son el estado CSS inicial. Las dos familias remotas se activan conjuntamente solo si los cinco grupos de fuente comprobados por FontFaceSet.load están cargados antes de 2,2 s desde el inicio de navegación. Error, resultado vacío/parcial, datos reducidos o plazo excedido mantienen respaldo. El stylesheet remoto se retira en estados no satisfactorios. El plazo es una decisión reversible: favorece estabilidad, pero puede impedir mostrar la tipografía deseada en conexiones lentas y no garantiza CLS cero. El servicio remoto sigue siendo una dependencia externa; valorar alojamiento propio autorizado antes del lanzamiento.
- Se conservan la composición, materialidad, motion y textos de Masterpiece. No se incluyen archivos de fuentes, se mantiene el proveedor remoto existente. No se han sustituido fotografías, capturas o informes por material inventado.
- `INVENTARIO_FOTOGRAFICO.json`: seis recursos provisionales, tamaño intrínseco real, SHA-256, páginas que los usan, encuadres y tamaños objetivo de originales. Algunas dimensiones declaradas de HTML no coinciden con los recursos conceptuales; se documenta sin modificar las dimensiones de maquetación de esta edición.

## Validación
- 128 renderizados Chromium (16 páginas × 8 anchos), con CSS/JS y recursos locales incrustados, fuentes remotas bloqueadas: 0 desbordamientos globales, 0 imágenes rotas, 0 errores JS registrados. No equivale a navegación HTTP E2E.
- 16/16 documentos preservan el árbol HTML al excluir el script de fuentes reubicado; imágenes y los dos scripts de interacción intactos.
- 14 comparativas de 7 secciones, 1440/390 px, conservan sus dimensiones. 13 comparaciones tienen diferencia media absoluta cero; la portada escritorio tiene diferencia media por canal 0,026 en JPEG. Capturas con movimiento reducido, dock oculto y recursos incrustados. No es una mejora visual de la tipografía definitiva.
- CDP confirma Inter/Inter Medium y Tinos como fuentes realmente renderizadas en la portada de respaldo. La resolución DNS del proveedor externo falla en el contenedor. Primera simulación por alias de fuente local no alcanzó el estado ready. Se repitió con una prueba separada del contrato de FontFaceSet.load simulado: 5/5 escenarios (bloqueado, CSS vacío, éxito simulado, éxito tardío, carga parcial). El éxito simulado no demuestra carga efectiva ni la geometría de Newsreader/Instrument Sans.
- No se han repetido pruebas de navegación real, WCAG integral, interacción completa, rendimiento ni usuarios. No hay prueba de impacto comercial.

## Puerta de autenticidad y siguientes acciones
1. Recuperar los originales reales del entrenador y confirmar autorización de publicación; evitar rostros identificables de clientes salvo consentimiento. Usar tomas reales, luz natural, espacios domésticos y detalles de técnica/material. No crear empleados/clientes inexistentes. No reescalar el boceto 405×283 como si fuera un original.
2. Capturar la app real de QA con datos sintéticos, verificar versión/funciones y anonimización. No mostrar acceso público ni pantallas inventadas. IRI: informe demostrativo real, anonimizado/sintético, no presentar el dossier conceptual como entregable efectivo.
3. Preparar encuadres de escritorio y móvil, revisar nitidez, peso, derechos, metadatos, contraste, accesibilidad. Los tamaños del inventario son objetivos de originales, no bytes que deban cargarse en cada dispositivo.
4. Verificar ambas familias reales, métricas, salto de línea, estabilidad de layout y comportamiento ante red lenta. Después validar composición y materialidad sobre las fotografías auténticas, coreografía de movimiento y experiencia emocional con usuarios reales.

No publicar. El salto visual definitivo permanece pendiente de los recursos auténticos y la certificación de fuentes.
