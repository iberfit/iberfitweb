# IDENTIDAD Y DESEO
Base CONFianza ZIP SHA-256 `8b5d4df311e733fe5d0ffa97e164db66875feac7e7f54a8e68c89465e7f4c948`; ZIP íntegro, extraído dos veces para comparación.

Cambios de producto: index.html y assets/home.css. 15 HTML idénticos; demás recursos, JS e imágenes intactos. Multiconjunto de palabras visible de las 16 páginas conservado; destinos de enlaces, imágenes y scripts conservados. No cambio de precio, condiciones, testimonios ni acceso a la app.

Decisiones autónomas: separar DOM de IRI en introducción, dossier, decisión; escena tecnológica amplia y encabezado serif; adaptar retícula <=900 px. Mantener CSS histórico fuera de las dos piezas. Se detectó y corrigió unión de palabras al ocultar un br del titular; se sustituyó por espacio normal y se repitió QA completo.

Pruebas: 112 renderizados Chromium en 320/390/680/768/1024/1440/1920; 36 espaciados ampliados; cinco comprobaciones funcionales o de estructura (menú/Escape, ancla de historia, reseñas manuales, FAQ, orientador/revisión/retroceso). Cero overflow, imágenes rotas, errores JS y rutas internas estáticamente inválidas. Capturas revisadas de IRI desktop/móvil y tecnología desktop. Las capturas de sección móvil pueden mostrar la barra fija dentro del recorte; no representan la posición de esta en todos los momentos de scroll.

Limitaciones: intento HTTP real devuelve ERR_BLOCKED_BY_ADMINISTRATOR; pruebas set_content con recursos incrustados, no E2E. Fuentes remotas abortadas para reproducibilidad; fallback, no certificación de fuentes definitivas. Sin pruebas físicas, auditoría WCAG completa, analítica de conversiones ni imágenes definitivas. CSS histórico mantiene deuda de cascada. Ninguna acción sobre GitHub, Supabase o producción.
