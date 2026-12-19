# Checkpoint DINAMISMO EDITORIAL
Base: IBERFIT_Atelier_Editorial.zip, SHA-256 58bf32d09b2997539e57ce364e52960b9c7847771aefdf2ae7b442a69df94463.
Producto modificado: assets/home.css y assets/home.js. Los 16 HTML, textos, enlaces, imágenes y restantes scripts son idénticos byte a byte a ATELIER. Documentación nueva: este informe, estudio y QA. No se ha modificado repositorio remoto, app ni producción.

Pruebas: 112 renderizados (16 × 7 anchos), 36 de espaciado ampliado, 5 interacciones de regresión y 5 específicas de movimiento, todas aprobadas; sin overflow, imágenes rotas, enlaces internos inválidos ni errores JS observados. Node --check home.js aprobado. En la primera prueba hubo overflow de 15 px a 768 px, corregido y repetida la batería completa. Capturas reales de Chromium revisadas para modalidades de escritorio; las vistas de sección pueden incluir la cabecera sticky por la técnica de captura.

Límites: Chromium con set_content e incorporación de assets locales. Navegación HTTP localhost y preview virtual bloqueadas por el entorno (ERR_BLOCKED_BY_ADMINISTRATOR). No es E2E. Fuentes remotas bloqueadas, uso de fallback. No certificación de contraste integral sobre imágenes, rendimiento físico, todos los navegadores, ventas o preferencia de usuarios. Las fotografías y capturas de app son provisionales. No se cambian precios ni políticas. Se mantiene la prioridad de no publicar.

Decisiones sin aprobación granular: nueva jerarquía espacial de modalidades (presencial destacado), posición de tecnología y parámetros de movimiento. Reversibles. Ver ESTUDIO_DINAMISMO_Y_PERCEPCION.md para fundamentos, hipótesis y próximas pruebas.
