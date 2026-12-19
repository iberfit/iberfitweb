# IBERFIT — Signature Art Direction 360

## Base y alcance
Encuadre Editorial 360, ZIP SHA-256 ddde86cc3cddb55cda76d5cbe2a5debefc2f20e140f5de801df8cf5453b5512b. Edición local independiente, no publicada. No se ha intervenido en GitHub, la app ni Supabase. Se conservan las 16 páginas, textos, enlaces, JS, fotografías conceptuales y el isotipo. Cambios de producto: home.css, secondary.css, grano-editorial.webp.

## Investigación aplicada
- On, nueva identidad centrada en la sensación humana, 30/06/2026: https://press.on-running.com/on-unveils-next-era-of-performance-innovation-and-reveals-sensation-first-run-brand-identity y campaña 30/07/2026 https://press.on-running.com/on-introduces-race-for-the-feeling-the-first-global-campaign-under-its-new-run-on-clouds-brand-platform — referentes creativos, no evidencia causal de ventas para IBERFIT.
- Tracksmith, That's Running: https://www.tracksmith.com/journal/article/thats-running — cultura y experiencia, no solo equipamiento.
- NN/g, https://www.nngroup.com/articles/principles-visual-design/ — escala, contraste, balance y agrupación; un plano editorial compartido, sin cajas redundantes.
- Tuch et al. (2012), DOI 10.1016/j.ijhcs.2012.06.003 — complejidad y familiaridad influyen en juicios estéticos tempranos. Originalidad sin desorientar.
- Miniukovich y Figl (2023), DOI 10.1016/j.ijhcs.2023.103103 — la familiaridad estructural se relaciona con confianza percibida. No cambiar navegación por una tendencia.
- NN/g, https://www.nngroup.com/articles/photos-as-web-content/ — fotografías informativas y auténticas; preservar rotulación provisional hasta sustituirlas.
- Chrome, https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/scrollytelling y https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/parallax-scroll-effects — movimiento subordinado a lectura y preferencias. No añadir un segundo motor de animación.

## Decisiones
1. Eliminar los fondos de las tres cajas de modalidades, conservar planos separados de imagen y texto. Los números pasan a ser un motivo editorial serif repetido en las etapas del método, no un nuevo isotipo. Ajustar aire, encuadres y proporciones. El motivo es una propuesta de identidad, no se afirma exclusividad jurídica.
2. Reducir la opacidad del grano al 54 % de su nivel anterior (máximo alfa 19 a 10), ajustar el campo mineral conservando la paleta. Cambio global reversible; no se añadió una imagen decorativa pesada.
3. El dossier tiene una superficie más limpia y luz localizada. Precio, orden de información y CTA conservados. No es un informe real.
4. Microinteracción del enlace fotográfico: transición de transformación de 280 ms solo en puntero fino con movimiento permitido. Mantener motor existente. No modificar texto de la portada ni su hero. Las demás secciones no tienen una nueva composición integral en esta fase.
5. La emoción y el deseo son objetivos creativos todavía no medidos. No se introducen mensajes comerciales, escasez ni testimonios nuevos.

## Dirección fotográfica auténtica (siguiente capa; no ejecutada)
| Escena | Qué mostrar | Dirección y control |
|---|---|---|
| Portada | Sesión real a domicilio | Plano amplio, luz natural lateral, espacio negativo a la izquierda, entrenador de espaldas o perfil no identificable. Comprobar recorte móvil. |
| Presencial | Trabajo de fuerza supervisado | Plano medio y detalle de material real, gesto de enseñanza, entorno residencial. Consentimiento de participantes. |
| Híbrido | Sesión presencial y autónoma | Contextos reales complementarios, actividad elegida por cliente, sin dar a entender videollamada. |
| Online | Plan y registro | Captura real de app con cuenta sintética sin datos personales, sin interfaz inventada. |
| Método | Corrección técnica y planificación | Secuencia documental de acciones verificables, no poses de stock. |
| IRI | Evaluación y muestra autorizada | Material real y datos sintéticos, no diagnóstico médico. |
| Historia | Detalles del oficio | No inventar escenarios históricos ni equipos. |
Conservar isotipo oficial en posproducción, colores naturales, no teñir uniformemente de verde. Preparar variantes de encuadre antes de optimizar peso; verificar licencias, consentimiento y privacidad. El paquete actual no contiene nuevas fotos auténticas ni capturas verificadas de la aplicación.

## QA realizado en esta edición
- 128 renderizados Chromium con recursos incrustados: 16 páginas × 8 anchos. Cero desbordamientos globales, imágenes rotas o errores JS observados. 16 HTML idénticos a Encuadre, destinos locales existentes, 8 anchos sin solapamiento foto/texto de modalidades.
- 9 comprobaciones de ancho y 5 de espaciado ampliado en portada, 5 interacciones/comprobaciones locales positivas. 6 comprobaciones de movimiento positivas (incluye preferencia manual, sistema, carrusel manual y ausencia de transición activa en flecha). No implica E2E.
- 16 capturas antes/después en 1440 y 390, con movimiento reducido y dock oculto. Revisión visual de modalidades e IRI. La portada conserva dimensiones: 1440×824 y 390×836, diferencia media JPEG por canal inferior a 0,04 niveles. No implica equivalencia de todas las interacciones.
- Modalidades: 1136→1111 px en escritorio y 2247→2128 px en móvil. No hay prueba de conversión o preferencia del usuario.
- Parseo superior de ambos CSS: cero errores. No es auditoría semántica completa. No se certifica WCAG ni rendimiento.
- Pendientes: fuentes efectivas (solicitudes remotas bloqueadas en el render), navegación E2E HTTP real, fotografías auténticas, revisión visual integral de interiores, dispositivos físicos y medición de percepción/rendimiento. Mantener noindex y no publicar.
