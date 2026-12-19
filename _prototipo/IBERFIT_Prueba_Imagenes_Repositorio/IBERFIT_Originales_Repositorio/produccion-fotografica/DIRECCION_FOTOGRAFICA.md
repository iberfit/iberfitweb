# IBERFIT — dirección fotográfica de campaña

**Estado:** originales pendientes de recuperación. No se reemplazó ninguna imagen de la web. No se publicó nada. Esta guía no acredita ninguna fotografía ni autoriza su uso.

## Dirección creativa
Entrenamiento personal a domicilio, rigor técnico y cercanía humana. Colores naturales; marca en el entorno digital y en prendas reales, sin logotipos inventados. Evitar gimnasios ficticios, entrenadores adicionales, poses de catálogo y escenas de videollamada. Rostro del entrenador discreto (espalda, perfil no reconocible, manos o planos abiertos). No publicar personas, domicilios identificables ni pantallas con información privada sin autorización.

| Escena | Acción y encuadre | Luz y composición |
|---|---|---|
| Portada | Entrenador en acción real, supervisando o preparando material; plano ambiental horizontal y variante vertical | Luz natural lateral, sujeto a la derecha en escritorio, espacio de lectura a izquierda; rostro discreto |
| Presencial | Corrección técnica de un ejercicio de fuerza con equipo disponible | Escena abierta, manos y gesto técnico; no poses |
| Híbrido | Preparación de una sesión supervisada con banda, mancuerna o plan real | Plano medio lateral; continuidad entre material y planificación |
| Online | Preparación o consulta autónoma de una sesión, sin videollamada | Mesa o espacio doméstico real; una pantalla sin datos personales |
| Método | Detalle de evaluación o control de carga, anotación o gesto técnico | Encuadre cercano, luz suave, sin fingir resultados |
| Tecnología | Capturas de la app real en entorno autorizado con datos demostrativos, no pantalla generada | Mostrar plan, sesión y seguimiento según función efectivamente disponible; revisión de datos y versión previa al uso |

## Preparación local de las fotografías
El script utiliza Pillow y no modifica HTML ni originales. Rellena el manifiesto de ejemplo solo con fotografías originales y permisos documentados; puedes usar un original por dispositivo o dos encuadres diferentes. El foco se expresa en coordenadas normalizadas entre 0 y 1. La autorización es una declaración de quien proporciona las fotos, no una comprobación independiente. No publiques el manifiesto, los originales ni datos identificativos. Ejecuta desde esta carpeta `python preparar_fotografias.py manifest.json salida-nueva`. La salida contiene variantes WebP, hashes y hoja de revisión; no son una publicación automática. La tecnología requiere un proceso separado de captura y revisión de privacidad. Los límites de resolución son objetivos de campaña, no requisitos universales; pueden revisarse si el encuadre final lo justifica.

## Integración posterior
Revisar visualmente cada recorte, confirmar procedencia y permisos; introducir `<picture>` y `srcset` donde corresponda, mantener dimensiones/reserva de espacio y prioridad de portada, carga diferida bajo el primer pliegue; eliminar notas de provisionalidad exclusivamente de recursos autorizados. Verificar foco, contraste, recortes, tamaño de transferencia y LCP real. No desplegar sin autorización.

## Referencias contrastadas
- https://www.tracksmith.com/pf/journal/article/thats-running-no-days-off — narrativa deportiva humana.
- https://www.nngroup.com/articles/photos-as-web-content/ — relevancia de las fotografías.
- https://www.nngroup.com/articles/7-tips-memorable-imagery/ — utilidad y memorabilidad de imagen.
- https://web.dev/learn/images/prescriptive — encuadres específicos por dispositivo.
- https://web.dev/articles/serve-responsive-images — tamaños adaptativos y rendimiento.

## QA
10 pruebas unitarias con imágenes sintéticas desechables: tamaños, conservación del original, metadatos, consentimiento declarado, hash provisional bloqueado, baja resolución, salida existente, duplicados, ruta fuera de carpeta, foco y SHA erróneos; se incluye también rechazo de lista vacía. Ver detalle en QA_FOTOGRAFIA.txt. Ninguna prueba certifica la autenticidad de una imagen real, la estética, o la navegación de la web.
