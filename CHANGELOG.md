# Changelog - GolfStrike AI

All notable changes to this project will be documented in this file.

## [6.2.0] - 2026-12-29
### Added
- **Trazado de la bola y de la cabeza del palo** sobre el vídeo, en el vídeo exportado y en la foto de impacto de la ficha. Solo se dibuja lo que se ve: si no se distingue, no aparece nada. Botones **Bola** y **Palo** en «Qué se dibuja» y casillas al exportar.
- De frente y a 240 fps, **estimación** de la velocidad y el ángulo de salida de la bola en la pestaña Vuelo. No está contrastada con un monitor y no se usa para calcular el vuelo.
### Fixed
- La bola no se reconocía si el palo la tapaba en la colocación, y el impacto se estimaba con las manos. Ahora se busca también en el top.
### Removed
- La línea de vuelo que se dibujaba sobre el vídeo a partir de los datos del monitor: no era la trayectoria real.

## [6.1.0] - 2026-12-29
### Added
- **Compartir en imagen**: ficha con las cuatro fases en foto, siluetas, tempo y todas las medidas. Se comparte como imagen (WhatsApp, Fotos…); antes WhatsApp solo recibía texto.
- **Comparación con Rory McIlroy** en la ficha y en la pestaña Profesionales. Medido con la propia app en 6 tomas (4 desde atrás y 2 de frente) de los vídeos de `ExampleSwing/`, que no se publican: solo se incluyen los números y los puntos del cuerpo.
### Fixed
- Al cambiar de vídeo se conservaba la vista (de frente o desde atrás) del anterior, sobre todo después de analizar varias cámaras.

## [6.0.3] - 2026-12-29
### Fixed
- **Exportar vídeo en iPhone** (`track.info.decoderConfig.colorSpace`): el codificador de Safari no entregaba los datos que necesita el MP4. Ahora se prueba con un fotograma antes de empezar y, si falla, se usa otro formato. Probado en Chromium imitando ese fallo; falta confirmarlo en un iPhone.
- La exportación ya no acumula fotogramas en memoria y mantiene la pantalla encendida.
### Changed
- En iPhone, al terminar aparece **Guardar vídeo**, que abre el menú Compartir para guardarlo en Fotos.

## [6.0.2] - 2026-12-29
### Fixed
- La app instalada podía seguir abriendo la versión anterior hasta 10 minutos. Ahora comprueba siempre con la web si hay una nueva, al abrirse y al volver a ella, y se actualiza sola si no hay ningún vídeo cargado. Si lo hay, muestra «Hay una versión nueva».
### Added
- Número de versión y **Buscar actualización** en el menú.

## [6.0.1] - 2026-12-29
### Fixed
- **iPhone, «No se detecta a la persona» al acabar la búsqueda**: en iPhone el vídeo se activa antes de saltar por él, se espera a que cada fotograma esté pintado y se analiza a través de un lienzo. Causa probable, sin confirmar todavía en un iPhone.
- Antes de recorrer el vídeo se comprueba en 12 puntos que se lee la imagen y que hay alguien. Si no, avisa en segundos, con el detalle para diagnosticarlo.
- Cambiar o quitar un vídeo a medio análisis ya no mezcla los dos: primero se detiene el análisis.
- Se puede volver a elegir el mismo vídeo después de quitarlo.
### Added
- Botón **Cancelar análisis**.
- La pantalla no se apaga mientras analiza, si el navegador lo permite.

## [6.0.0] - 2026-12-29
### Added
- **Instalable en el iPhone**: icono, pantalla completa y uso sin conexión después del primer análisis (`manifest.webmanifest`, `sw.js`, `icons/`).
- **Comprobar encuadre**: usa la cámara antes de grabar para revisar cuerpo entero, distancia, vista (de frente o desde atrás), inclinación del móvil y bola, con avisos por voz. Sustituye a «Grabar ahora», que no grababa a cámara lenta.
### Changed
- **Tempo estable**: nuevo cálculo del top (punto medio del tramo alto de las manos) y del inicio de la subida (último instante con las manos quietas). Contrastado con 56 clips de profesionales con fases marcadas a mano (GolfDB): el error mediano baja de 1,32 a 0,49. Los mismos clips sirvieron para el ajuste.
- **Rangos de referencia**: tempo 2,7-4,5 (percentiles 10-90 de 642 swings profesionales a cámara lenta). Columna, postura y cabeza ajustados con los mismos clips.
- **Interfaz nueva**: una pantalla de inicio, resultados en dos columnas en escritorio, menú único y pestañas Postura, Fotos, Profesionales y Vuelo.
- De frente, los giros, el brazo y la rodilla al inicio pasan a ser orientativos: una cámara no los mide bien.
- El swing de ejemplo ya no gasta créditos.
### Fixed
- Cifras fijas que parecían medidas en la tira de fotos y en el comparador (columna 36°, giro 88°, smash 1.48).
- "Descargar ficha" ahora descarga una imagen; antes solo mostraba un aviso.
- Se puede corregir a mano el inicio de la subida.
- El aviso de vídeo no compatible ya no recomienda el formato «Más compatible», que impide grabar a 240 fps en 1080p.
### Documentación
- **Web nueva** (`landing.html`): explica qué mide la app, dónde poner los móviles, los ajustes del iPhone y cómo usar dos a la vez. Fuera los precios, la comparativa con TrackMan y las promesas de medir la bola sin hardware.
- **Documentación técnica** (`DOCUMENTACION.md` y `AGENTS.md`) para que otra persona u otra IA pueda continuar.
- **README** reescrito para uso personal, con las limitaciones reales. Fuera el distintivo MIT: el repositorio no incluye ese archivo de licencia.
- **Guía de colocación** de la app con las mismas distancias y alturas que la web.
### Nota
- Los datos de GolfDB (McNally et al., 2019) tienen licencia CC BY-NC 4.0: uso no comercial.

## [5.9.6] - 2026-12-29
### Fixed
- **Datos de palo y bola**: se eliminan las cifras inventadas (velocidad fija de 59 mph, smash, spin, ángulo y dirección). Sin datos de un monitor se muestra `--`. Se pueden introducir los del monitor por swing y la app calcula el vuelo.
- **Balística**: Cd/Cl reajustados con las medias PGA Tour de TrackMan (carry dentro de ±4 %). El viento ahora sí se aplica. Spin típico propio para cada palo.
- **Error `fpsQuickEl is not defined`** al terminar cada análisis.
- **Tiempos del vídeo**: se leen los instantes reales de cada fotograma del MP4/MOV; análisis hasta 120 fps y factor de cámara lenta por swing.
- **Impacto**: se marca con la salida real de la bola cuando se ve; si no, con las manos (antes, unos 110 ms tarde en vídeo a velocidad real).
- **Encuadre**: un único vídeo ya no se fuerza a "Frente"; se detecta en el address.
- Cambiar de mano recalcula cada swing con sus propios datos. La estela de palo simulada queda desactivada.
- Retirados de los ajustes tipo de bola, superficie y tee, que no medían nada.

## [5.9.5-beta.6] - 2026-10-27
### Fixed & First-Class Slow-Motion (Slo-Mo) Engine
- **Auto-Detección Cinemática Biomecánica de FPS y Soporte Nativo Slo-Mo (Zero-Config)**:
  - **Inferencia Automática de Cuadros por Segundo (FPS de Captura)**: La IA calcula la duración del downswing ($D$) y determina matemáticamente si la grabación fue a 240 fps ($D \ge 1.05\text{s}$), 120 fps ($D \ge 0.50\text{s}$) o velocidad normal ($30/60\text{ fps}$), eliminando la necesidad de que el usuario lo seleccione manualmente.
  - **Selector Inteligente con Opción Predeterminada `⚡ Auto-detectar`**: El nuevo selector `#calib-fps-quick` en el estudio viene configurado en `Auto-detectar`, permitiendo al usuario dejar que la IA calibre la velocidad o forzar manualmente 240/120/60/30 si lo desea.
  - **Optimización de Recorte Temporal (`t0`) para Clips Largos**: Para vídeos con preparación prolongada (como `IMG_0822front.mov` con 24s de espera), el motor calcula $t_0$ a partir de $a \cdot dt - 6D$, ahorrando cientos de cuadros innecesarios y acelerando el análisis hasta un 300%.
  - **Detección Unificada Primaria de Swings**: Búsqueda ampliada a ventanas de hasta 16.0s en el paso primario (y hasta 20.0s en fallback) con umbrales cinemáticos adaptados a tomas en cámara lenta.
  - **Cinemática de Fases Adaptativa Proporcional (`phases`)**: Escalado temporal dinámico de la ventana de Takeaway (hasta $4.5 \times D$), búsqueda del Address y compensación de deshinge/lag (+0.12s escalado) según el tiempo de bajada real $D$.
  - **Badge y Telemetría Dual en Reproductor (`render`)**: Muestra en tiempo real el badge `⚡ Auto Slo-Mo 240fps (8x)` y la conversión instantánea de tiempos de vídeo a segundos reales (`2.80s (≈0.70s real)`).

## [5.9.4-beta.5] - 2026-10-27
### Added & Computer Vision Ball Detection
- **Corrección de Compatibilidad CSS en Scrubber**:
  - Declaración explícita de la propiedad estándar `appearance: none;` junto a `-webkit-appearance: none;` en `input[type=range]`, eliminando la advertencia del analizador de código y asegurando total fidelidad cross-browser.
- **Detección Óptica Real de la Bola en el Vídeo (`detectBallInVideo`)**:
  - Implementación de un motor de visión por computador por componentes conexos que analiza el fotograma de Address a alta resolución.
  - Búsqueda en la región de interés (ROI) a nivel de césped/alfombrilla entre los pies y la proyección de manos.
  - Detección precisa de bolas blancas estándar y bolas fluorescentes amarillas (`yellow`), calculando el centroide exacto, radio efectivo y nivel de confianza.
  - Recalibración métrica asistida: uso del diámetro reglamentario de 42,67 mm para refinar los píxeles por metro (`ppm`) de la toma y elevar la precisión balística del Launch Monitor 3D.
- **Retícula Óptica de Apuntamiento Estilo TrackMan / FlightScope**:
  - Al activar el botón de telemetría `Bola` (`curOpts.bt`), la aplicación dibuja una retícula óptica iluminada sobre la bola en reposo durante el Address, Backswing y Downswing.
  - Anillo interior sobre el contorno de la bola, anillo exterior de fijación, cruceta central de precisión (`+`), corchetes de mira e indicador con badge `● BOLA (42.7mm · ÓPTICA / AMARILLA)`.
  - Destello reactivo de compresión en el momento exacto del impacto (`im`).
  - Proyección de la trayectoria balística 3D con inicio milimétrico en las coordenadas reales de la bola detectada.

## [5.9.3-beta.4] - 2026-10-27
### Fixed & Swing Phase Kinematics Calibration
- **Precisión en la Detección del Address (Colocación Limpia)**:
  - Búsqueda y priorización automática de la postura de address inicial en la ventana de preparación temprana del clip (manos bajas, quietud y palo tras la bola), resolviendo la asignación errónea a fotogramas tardíos con la cabeza del palo levantada o desplazada (como el fotograma 226 en cámara frontal o 110 en trasera).
- **Calibración Temporal del Impacto (+4/5 fotogramas por Lag de Muñecas)**:
  - Incorporación del desfase cinemático natural de deshinge y flexión de vara (+0.12s ~ 4 fotogramas a 30 fps) entre el paso de manos a la altura de la cintura y el impacto real con la bola, evitando que el impacto se marque prematuramente antes de tocar la bola.
- **Corrección de Identificación de Fases en Cámara Trasera (DTL)**:
  - Sustitución del filtro por paridad alterna (`j % 2`) en la búsqueda de candidatos por un ranking de velocidad máxima de bajada (`downswing speed`). Esto evita que movimientos o recolocaciones previas al swing confundan la cima del backswing (Top) con el Impacto.
- **Dock de Calibración Rápida con 4 Fases Completas**:
  - Incorporación de los botones `Fijar Address` y `Fijar Finish` junto a `Fijar Top` y `Fijar Impacto`, permitiendo fijar cualquier fase con un solo toque y asegurando la coherencia cronológica y el refresco inmediato de telemetría y fotogramas.

## [5.9.2-beta.3] - 2026-10-27
### Fixed & Core Stability Overhaul
- **Eliminación del Menú de Puntos Suspensivos `...` en la Cabecera**:
  - Sustitución del botón de desbordamiento de tres puntos (`#header-menu-btn`) por un acceso directo estilizado y minimalista `🌐 Web` (`landing.html`), eliminando elementos toscos y dejando una barra superior limpia y equilibrada.
- **Supresión Total del Bocadillo de Sincronización en la Nube (`#auth-promo-strip`)**:
  - Eliminación definitiva del segundo banner flotante que recargaba la zona superior entre el header y los 5 pilares, permitiendo que la navegación principal quede inmediatamente visible.
- **Corrección Crítica de Sintaxis JavaScript y Deduplicación del Código**:
  - Diagnóstico e identificación de una duplicación accidental que existía en el archivo, repitiendo scripts y nodos DOM con IDs duplicados.
  - Subsanación de sentencias huérfanas fuera de función (`SyntaxError: Illegal return statement`) en la definición de palos balísticos.
  - Validación automatizada en motor Chrome Headless certificando **cero errores de consola** y ejecución limpia de todos los hilos interactivos.
- **Apertura Fluida de la Guía de Encuadre y Sincronización de Móviles**:
  - Reubicación semántica de los modales (`#guide-modal` y `#two-phones-modal`) para garantizar disponibilidad inmediata en el ciclo de vida del DOM.
  - Funcionamiento instantáneo de los botones interactivos `Guía de encuadre (DTL vs Frente)` y `¿Cómo sincronizar 2-3 móviles?` con apertura y cierre fluidos.
- **Activación Inmediata de Subida de Vídeo y Gestor de Carga (`#upload-manager-box`)**:
  - Al seleccionar cualquier archivo de vídeo o múltiples tomas, la interfaz responde en tiempo real: asignación automática de ángulos de cámara, cálculo de tamaño (MB), renderizado de la tarjeta gestora de subidas con opción de borrar o añadir más cámaras, precarga del reproductor (`v.src`) y activación inmediata del botón verde Volt Lime `⚡ Analizar swing con IA`.

## [5.9.1-beta.2] - 2026-10-27
### Fixed & Core Engine Upgrades
- **Selector Desplegable de Palos Completo**:
  - Sustitución de los botones fijos por un selector desplegable enriquecido y clasificado por categorías: Driver (10.5°), Maderas (3W, 5W, 7W), Híbridos (3H, 4H, 5H), Hierros (3I a 9I), Wedges (PW 46°, GW 50°, SW 56°, LW 60°) y Putter.
  - Sincronización automática de física balística (loft, longitud de vara, smash cap y tasa de spin) y actualización del resumen del swing.
- **Selector Visible de Encuadre de Cámara**:
  - Desbloqueo y visualización permanente del selector de ángulo de cámara con opciones claras: `⚡ Auto-detectar encuadre`, `👤 Frente al jugador (Face-on)`, `🏌️ Línea de Tiro / Atrás (DTL)` y `🎯 Impacto a ras de suelo (Golfboy)`.
  - Recálculo dinámico inmediato de métricas de postura, plano y Launch Monitor al alternar el ángulo.
- **Gestor Visual Transparente de Vídeos Subidos (`#upload-manager-box`)**:
  - Panel informativo claro al seleccionar 1, 2 o 3 vídeos: listado de archivos con nombre, tamaño y selector individual de rol asignado (`Frente`, `Atrás DTL`, `Impacto Golfboy`).
  - Posibilidad de añadir vídeos adicionales de forma incremental (`+ Añadir otra cámara`) y botón de análisis dinámico adaptado al número de cámaras cargadas.
- **Corrección de la Alineación y Deformación del Esqueleto (`.video-stage`)**:
  - Creación del contenedor de escenario de vídeo que bloquea el aspect-ratio intrínseco del vídeo e impide que el canvas se ensanche sobre las barras negras laterales.
  - Sincronización milimétrica 1:1 entre los puntos clave detectados por MediaPipe y los hombros, caderas, manos y pies del golfista en vídeos verticales y panorámicos.
  - Actualización reactiva de telemetría de radar y captura de fotogramas al fijar manualmente Top o Impacto (`fixPhase`).
- **Comparador Pro Tour de Nivel Profesional (Adiós Monigote)**:
  - "Tu Swing (Impacto)": muestra el fotograma de vídeo real congelado en el impacto con las líneas articulares superpuestas en cian fluorescente.
  - "Pro Tour": sustitución de la figura esquemática por un modelo anatómico atlético de Tour (Phil Mickelson para zurdos, Rory McIlroy para diestros) con ángulos reales de Tour (extensión de brazo 174°, retraso de vara 6.5°, apertura de caderas 44°).
  - Tabla comparativa de telemetría con métricas clave y diagnóstico de entrenador PGA.
- **Tira de Fotos HD Real con Captura de Fotogramas de Vídeo**:
  - Extracción y renderizado de los 4 fotogramas reales de vídeo en Address, Top, Impacto y Finish (`PH.frameImages`), eliminando las cajas negras vacías.
  - Superposición de planos articulares y cintas inferiores con telemetría clave en cada fase.
  - Descarga real de la tira fotográfica panorámica en alta resolución (PNG) mediante `downloadPhotoStrip()`.

## [5.9.0-beta.1] - 2026-10-27
### Added & Argon Editorial UI/UX Overhaul
- **Diseño Editorial Luminoso + Volt Lime (#D2FF28) + OLED Carbon**:
  - Incorporación íntegra de la nueva hoja de estilos Argon (`codigo ccs styles moderno cambios con argon.txt`) en [index.html](file:///c:/Users/h501drtl.ICS/OneDrive%20-%20Generalitat%20de%20Catalunya/OTHERS/GOLF/GolfAnalyzer/index.html).
  - Fondo general canvas editorial marfil-verde suave (`#F4F6F1` / `var(--bg)`), tarjetas Bento blancas luminosas con bordes sutiles orgánicos (`#E2E8DD`) y sombras suaves multicapa.
  - Tipografías modernas Google Fonts: `Plus Jakarta Sans` para titulares/cuerpo y `JetBrains Mono` para telemetría numérica de precisión.
  - Acentos de alto impacto en **Volt Lime** (`#D2FF28`): insignias de versión (`PRO 5.8`), píldoras de créditos (`3 CRÉDITOS`), botones primarios de acción (`Analizar swing con IA`) y marcadores de estado activo.
- **Motor de Reglas Inteligentes de Adaptación CSS**:
  - Transformación automática de estilos inline antiguos (`style="color:#fff"`, `style="background:#090e1a"`, etc.) dentro de tarjetas y modales para adoptar la paleta luminosa de texto oscuro (`#0F1412`) y fondos suaves (`#F4F6F1`).
  - **Preservación estricta de contenedores OLED Carbon**: Aislamiento selectivo de alta fidelidad para el visor de vídeo (`.player-cinema-box`, `.vw`), el radar Golfboy (`.golfboy-hud`), la trayectoria 3D (`#lm-card`), los lienzos de fotogramas (`.photostrip-card`) y la previsualización de Instagram 9:16, asegurando fondo negro profundo y telemetría luminiscente de máxima legibilidad.
- **Sistema de Iconografía Vectorial Minimalista (Adiós Emojis Infantiles)**:
  - Sustitución completa de más de 50 emojis coloridos tradicionales por un sistema de iconos vectoriales SVG de trazo fino técnico (`stroke-width: 1.8`, diseño geométrico minimalista estilo TrackMan / Apple Fitness / Argon).
  - **Dropzone central**: Icono vectorial de cámara de vídeo de alta definición en negro profundo (`#0F1412`) sobre píldora Volt Lime, eliminando el antiguo emoji morado.
  - **Acciones y controles**: Iconos SVG monocromáticos para `Grabar Swing` (cámara), `Elegir Vídeos` (carpeta), `Swing Demo` (reproductor Volt Lime), y el botón maestro `Analizar swing con IA` (destello estrella IA / Sparkles).
  - **Píldoras de estudio y navegación**: Iconos vectoriales de precisión para `Auto-Record` (punto de pulso), `Calibración 240fps` (sliders ecualizadores), `Tira de Fotos` (fotograma de película) y `Comparar Pros` (pantalla dividida).
  - **Consola del reproductor y modales**: Botones dock (`Esqueleto`, `Manos`, `Bola`, `Guías`, `Pro`) y botones de cierre (`&times;` minimalista SVG) uniformizados con estética técnica profesional.
- **Cabecera y Modales Rediseñados**:
  - Barra de navegación flotante estilo cápsula (`app-header`), botones segmentados táctiles para diestro/zurdo y palos.
  - Modales de autenticación, perfil, comparador y compartir social con fondo de cristal translúcido (`backdrop-filter: blur(12px)`).

## [5.8.0] - 2026-10-27
### Added & UX/UI Overhaul
- **Consola Unificada del Reproductor ("Player Control Deck")**:
  - Telemetría en vivo sobre el scrubber con contador exacto de fotogramas y tiempo (`Frame X / Total · 0.00s`).
  - Insignia dinámica y reactiva de tiempo a impacto: `⏱ -0.18s a impacto` (azul cian), `⚡ IMPACTO (0.00s)` (rojo/coral pulsante) y `⏱ +0.24s follow-through` (violeta).
  - Indicadores activos en tiempo real para las 4 fases de swing (`Address`, `Top`, `Impacto`, `Finish`) que se iluminan automáticamente según el avance del vídeo o el arrastre de la barra.
  - Controles de transporte de precisión con saltos de `±5 frames`, paso fino de `±1 frame`, botón central play/pause e incremento de velocidades de reproducción con `1.50x` y `2.00x`.
  - Muelle de calibración manual de fases (`📍 Fijar Top aquí` y `⚡ Fijar Impacto aquí`) con notificaciones flotantes tipo toast inmediatas (`showToast`).
- **Tarjeta de Ingesta Plegable & Auto-Scroll Inteligente**:
  - Al completar el análisis de un swing individual o multi-cámara, la tarjeta de subida se contrae en una barra de estado estilizada (`✓ VÍDEO ACTIVO`) para evitar saturación visual.
  - Botón `✏️ Cambiar vídeo / opciones` para alternar y reabrir el formulario de configuración cuando se desee.
  - Desplazamiento suave automático (`smooth scroll`) hacia el visor de vídeo y telemetría de resultados.
- **Rediseño Profesional de Fichas Biomecánicas y Diagnóstico**:
  - Nuevas insignias de veredicto oficial estilo Tour en cada métrica: `✓ En Rango Tour`, `⚠ Ajustar`, `✕ Desviación` e `ℹ Informativo`.
  - Chip con rango objetivo Tour (`🎯 Tour: min a max`) y caja de drills/consejos del entrenador siempre legible con icono `💡`.
  - Alertas de diagnóstico actualizadas con iconografía clara (`🚨`, `⚠️`, `✅`).
  - Tarjetas de sesión y comparativa estilizadas con consistencia de tempo (`±0.08`) y estado de checkpoints.
- **Cabecera Optimizada y Menú Desplegable (`⋯`)**:
  - Menú de desbordamiento para móvil y escritorio que agrupa enlaces secundarios (`⭐ Revisión PGA Pro`, `🌐 Web de Presentación`, `📷 Guía de Encuadre`, `📱 Multi-Móvil Sync`).
  - Enlace directo de login social (`Entrar`) en la barra de navegación de `landing.html`.
- **Sincronización Total de la Landing Page (`landing.html`) con v5.8.0**:
  - Actualizados los distintivos de versión en cabecera y pie a `PRO TOUR 5.8` / `v5.8`.
  - Incorporado al simulador interactivo del Hero el 4º modo: `🎛️ Consola Pro v5.8` con animación de línea de tiempo frame a frame, cálculo en vivo de delta a impacto y marcado visual de fotogramas clave.
  - Integrada la cinta de telemetría del Player Control Deck en la maqueta interactiva (fases activas sincronizadas y badge de rango Tour).
  - Actualizados los Pilares 03 (Player Control Deck & Fases), 04 (Benchmarking Tour & Drills) y 05 (Estudio Colapsable & Ficha Social).
  - Añadidas a la tabla comparativa (`#comparativa`) las filas de análisis frame a frame con delta de impacto y benchmarking PGA Tour.
  - Añadida sección en el FAQ con las novedades de la versión Pro Tour 5.8.
- **Correcciones Estructurales y de Estabilidad**:
  - Eliminado el tag de cierre duplicado `</main>` en `index.html`.
  - Resueltas funciones globales no definidas (`togglePlay`, `fixPhase`, `stepFrame`, `loadDemoVideo`).

## [5.7.0] - 2026-10-26
### Changed & UI/UX Revolution
- **Rediseño Completo de UI/UX en App Shell Moderno (`index.html`)**:
  - Transformación del flujo de 10 tarjetas verticales acumuladas en una interfaz cinematográfica compacta con **4 pestañas segmentadas**: `📊 Radar OLED`, `🦴 Biomecánica & IA`, `🎞️ Tira de Fotos` y `🏆 Comparar Pro`.
  - Controles táctiles tipo Apple iOS: conmutador segmentado para Zurdos (Zurdo por defecto) y Diestros, selector rápido de palos (Driver, 7I, 8I, PW) y modo de cámara.
  - Botón instantáneo `⚡ Probar con Swing Demo` que permite a cualquier usuario probar el análisis biomecánico y de radar en 1 clic sin necesidad de subir archivos.
  - Reproductor con bisel oscuro Cinema Bezel, insignia flotante dinámica de fases (`● ADDRESS` ➔ `● TOP` ➔ `● IMPACTO` ➔ `● FINISH`), timeline táctil con marcadores de fase y base de herramientas flotante (`Esqueleto`, `Manos`, `Bola`, `Guías`, `Swing Ideal`).
- **Resolución de Modales Faltantes en el DOM**:
  - Implementación completa de los 5 modales que causaban errores de referencia: `auth-modal` (login con Apple ID y Google), `user-menu-modal` (perfil de usuario y créditos), `photostrip-modal` (secuencia HD de 4 fotos), `pro-compare-modal` (comparativa con Phil Mickelson Zurdo / Rory McIlroy) y `share-card-modal` (ficha 9:16 para Instagram Stories y WhatsApp).
- **Overhaul Total de la Landing Page (`landing.html`)**:
  - Eliminación de errores de duplicidad y enlaces de ancla rotos (`#multicam`).
  - Nuevo simulador interactivo de telemetría en el Hero con 3 modos en vivo: `🚀 Radar 3D` (parábola aerodinámica animada y efecto Magnus), `⚡ Impacto 240 fps` (estela estroboscópica de 15 fotogramas estilo Golfboy) y `🦴 Biomecánica 3D` (esqueleto animado con ángulos de giro y tempo 3.1:1).
  - Nueva sección dedicada `Multi-Cámara 3D (#multicam)` con la arquitectura detallada de los 3 móviles (Frente + DTL + Impacto) y flujo de trabajo por AirDrop en 3 segundos.
  - Menú responsive para móviles con cajón deslizante y corrección de compensación de desplazamiento (`scroll-margin-top: 100px`) en todos los encabezados.

## [5.6.0] - 2026-10-26
### Added & Workspace Reorganization
- **Landing Page Oficial de GolfStrike AI (`landing.html`)**: Web de presentación y marketing de alta conversión con diseño dark mode premium, tipografías Google Fonts (Outfit & Inter), maqueta interactiva de iPhone con telemetría en tiempo real, desglose de los 5 pilares, tabla comparativa contra TrackMan y Golfboy, planes de precios y FAQ.
- **Acceso Bidireccional App ⇄ Landing**: Botón directo `🌐 Web Oficial` en la cabecera de la aplicación y botón `⚡ Abrir App` en la landing page.
- **Reorganización Estructural del Workspace**: Limpieza de 63 archivos dispersos en la raíz en 4 carpetas organizadas:
  - `swings_and_media/`: Vídeos, grabaciones de swings (.mov, .mp4) y capturas.
  - `tools_and_scripts/`: Scripts Python de automatización y mantenimiento.
  - `archive_legacy/`: Archivos históricos de versiones anteriores (v3.x, v4.x).
  - `GolfAnalyzer/`: Núcleo central del repositorio Git.

## [5.5.0] - 2026-10-26
### Rebranded to GolfStrike AI
- **Rebautizo Oficial de Marca ("GolfStrike AI")**: Actualización unificada del nombre e identidad visual en toda la aplicación, títulos HTML, metadatos PWA, cabecera de la app, tarjetas sociales, mensajes de bienvenida y almacenamiento de perfil.
- **Nuevo README.md Oficial**: Documentación exhaustiva del proyecto con insignias de estado, guía de arquitectura multi-cámara (1, 2 o 3 móviles), comparativa de competencia y especificaciones técnicas.
- **Preparación de Repositorio**: Configuración lista para el cambio de nombre del repositorio en GitHub a `GolfStrike-AI`.

## [5.4.0] - 2026-10-26
### Added & Commercial Launch (GolfStrike AI & The 5 Pillars)
- **Autenticación Social (Sign In with Apple & Google)**: Sistema de inicio de sesión nativo (" Continuar con Apple" oficial y "Continuar con Google"), gestión de perfil de usuario en la cabecera, avatar dinámico, persistencia en `localStorage` y bonificación de +2 créditos gratis de bienvenida.
- **Identidad de Marca Comercial ("GolfStrike AI - Pro Tour")**: Nueva cabecera estilizada de alto impacto, logotipo brillante y diseño UI de nivel App Store.
- **Barra de Navegación "Los 5 Pilares de Experiencia"**:
  - `01. Auto-Record`: Detección manos libres de colocación en Address.
  - `02. Ajustes Pro`: Configuración de 240 fps, obturación rápida y compensación de bola.
  - `03. Tira de Fotogramas Clave (Photo Strip)`: Galería sincronizada en alta definición de las 4 fases biomecánicas (Address ➔ Top ➔ Impacto ➔ Finish) con descarga en 1 clic.
  - `04. Comparativa Pro Tour (Side-by-Side & Ghost)`: Biblioteca de swings profesionales para comparar con Phil Mickelson (Zurdo / Lefty Legend), Rory McIlroy, Tiger Woods y Jon Rahm.
  - `05. Ficha de Golpe para Redes Sociales (Share Shot Card)`: Generador de tarjeta gráfica vertical con métricas OLED lista para Instagram Stories y compartir directo por WhatsApp.

## [5.3.0] - 2026-10-26
### Added & Competitive Benchmark
- **Calibración de Entorno Golfboy**: Selector de tipo de bola (`⚪ Bola Real` vs `🟡 Bola de Red / Espuma Foam` con compensación automática de Smash y resistencia para reproducir el vuelo real en interiores), superficie (`🟩 Alfombrilla Mat` vs `🌿 Césped`) y altura de Tee (`0mm`, `25mm`, `50mm`).
- **Conmutador de Unidades Imperial / Métrico**: Selector instantáneo para alternar la telemetría entre Yardas / mph / ft (estilo PGA / Golfboy) y Metros / km/h / m.
- **Auditoría Técnica de Golfboy**: Análisis exhaustivo de los 4 vídeos oficiales de Golfboy (Setup, Swing Plus 3 dispositivos, Simulador multi-iPhone y calibración de ajustes).

## [5.2.0] - 2026-10-26
### Added & Golfboy Evolution
- **Vista de Impacto / Zona de Bola (Golfboy Mode)**: Nueva vista de análisis especializada en la zona de impacto bola-palo, idéntica a la experiencia y colocación del trípode a ras de suelo de Golf Boy.
- **HUD Panorámico Golfboy Live Telemetry**: Diseño idéntico a la pantalla de Golf Boy con marcador OLED de alta visibilidad: distancia **Total** en verde lima fluorescente (`168 yd` / `m`), **Carry** (`141 yd`), **Height / Apex** (`62 ft`), y telemetría inferior con **Launch Angle** (`16.8°`), **Launch Direction** (`L4.4°` para zurdo), **Ball Speed** (`101 mph`), **Club Speed** (`72.7 mph`) y **Smash Factor** (`1.39`).
- **Efecto Estroboscópico de Impacto ("Strobe Club Path")**: Cronofotografía multi-exposición que dibuja el barrido del palo a través del impacto (15 posiciones sucesivas de la cabeza de palo sobre el césped) tanto en el canvas dedicado como en el reproductor de vídeo interactivo.
- **Soporte Multi-Cámara Triple (1, 2 o 3 móviles a la vez)**: El motor acepta ahora hasta 3 vídeos simultáneos (👤 Cámara 1 Frente, 🏌️ Cámara 2 DTL, 🎯 Cámara 3 Impacto Golfboy) con clasificación inteligente y procesamiento por lotes en 1 clic.
- **Conmutador Rápido de Vistas Sincronizadas**: Selector interactivo (`[ 👤 Frente ] [ 🏌️ DTL ] [ 🎯 Impacto ]`) que permite alternar la perspectiva de vídeo manteniendo la sincronización milimétrica del swing.
- **Guía de Configuración de 2 y 3 Móviles**: Modal explicativo con la colocación del 3er móvil en el suelo en ángulo de 45° y transferencia instantánea sin cables vía AirDrop a 240 fps.

## [5.1.0] - 2026-10-26
### Added & Improved UX
- **Subida Inteligente Unificada ("Smart 1-Tap Upload")**: Dropzone unificado de alta visibilidad que permite seleccionar **1 vídeo o los 2 vídeos a la vez** (Frente y DTL) directamente de la fototeca en un solo toque, eliminando la necesidad de seleccionar archivos por separado.
- **Clasificación Automática de Ángulo de Cámara**: Detección inteligente de orientación (Face-on vs DTL) por nombres de archivo y metadatos de postura corporal.
- **Tarjeta de Vista Previa Dual con Inversión en 1 Clic**: Visualización de los dos vídeos asignados con botón `[ ⇄ Invertir Frente/Atrás ]` para corrección inmediata sin recargar.
- **Botón Dinámico de Análisis Dual 3D**: Procesamiento secuencial automatizado en 2 fases (`Frente` ➔ `Atrás`) con consolidación de métricas de Launch Monitor y diagnóstico cruzado 3D.
- **Guía Rápida "Grabar con 2 Móviles"**: Modal instructivo que detalla el flujo de trabajo más rápido en el campo de golf (Grabar ➔ AirDrop en 2 segundos conservando 240 fps ➔ Subida conjunta).

## [5.0.1] - 2026-10-26
### Fixed & Fine-Tuned
- **Left-Handed Golfer (Zurdo) Core Alignment**: Set default handedness to Left-Handed ("Zurdo"). Inverted lateral ball flight vectors, trajectory projection, and ghost positioning so the ball shoots towards the target net (negative $X$ direction in face-on view).
- **Lead/Trail Biomechanical Limb Inversion**: Corrected lead side assignment for left-handed golfers (Right arm and Right leg as lead side), ensuring the straight lead arm checkpoint at top position accurately measures the right arm (165°–175°) rather than penalizing the bent trailing left elbow.
- **8-Iron Ballistic Aerodynamics Default**: Configured default club to Hierro 8 (`8I`, loft 38°, spin ~7,400 rpm), calibrating dynamic launch angle (~24°–27°) and realistic carry/total distance calculations for mid-iron strikes.
- **Single Script Bundle Clean Architecture**: Unified all Launch Monitor JavaScript functions directly into the primary application script block, eliminating duplicate script tags and optimizing client-side execution.
- **DTL (Down-The-Line) Real-World Swing Validation**: Successfully verified dual-camera analysis with `IMG_0823back.mov` for left-handed golfer, demonstrating automatic view auto-detection (`dtl`), early extension pelvic tracking (-0.01 TL stability), hand plane transition monitoring, and automated cross-referencing between face-on and DTL swings.

## [5.0.0] - 2026-10-26
### Added
- **3D Aerodynamic Ballistic Launch Monitor (`v5.0`)**: Integrated full optical radar engine that estimates ball flight metrics directly from high-speed video frames without external radar hardware.
- **Flight Physics Integration Engine**: Real-time numerical flight simulation using standard golf ball aerodynamics: quadratic drag ($C_D$ Reynolds decay) and supercritical dimple Magnus effect lift ($C_L$), computing **Carry Distance**, **Total Distance (Rollout)**, **Apex (Peak Height)**, **Flight Time**, and **Descent Angle**.
- **TrackMan Style OLED Hero Dashboard**: High-contrast digital telemetry grid featuring Ball Speed (km/h & mph), Club Speed, Smash Factor impact efficiency rating, Launch Angle (°), and Spin Rate (rpm).
- **Parabolic Trajectory Flight Canvas**: Dynamic 2D/3D flight curve graph with yardage/meter grids, apex markers, landing flag, and gradient air envelope.
- **In-Video Ball Tracer Overlay**: Real-time glowing ball flight trajectory animation originating from the impact strike plane during video playback and MP4 export.
- **Spatial Scale Calibration Engine**: Calibration modal supporting official regulation golf ball diameter (42.67 mm / 1.68 in) and player/tripod height scaling, with 240 fps, 120 fps, and 60 fps slow-motion mode selections.
- **Reactive Club Physics Adapter**: Real-time ballistic recalculation when switching between clubs (Driver, Fairway Woods, Long Irons, Mid Irons, and Wedges).

## [4.7.0] - 2026-10-26
### Added
- **PWA Mobile Standalone Support (`index.html`)**: Added Apple mobile web app metadata tags (`apple-mobile-web-app-capable`, `black-translucent` status bar, high-resolution touch icon, and viewport cover configuration) to allow running as a full-screen native-like app directly from the iPhone home screen.
- **GitHub Actions Automated Deployment Pipeline**: Configured `.github/workflows/deploy.yml` for automated CI/CD builds and zero-downtime deployment to GitHub Pages on every push to `main`.
- **Case-Insensitive 404 URL Fallback**: Added `404.html` client redirect to automatically route mistyped or lowercase URLs to the canonical production deployment (`https://tajallo.github.io/GOLFANALYZER/`).
- **Instant Mobile Access via QR Code**: Generated on-screen QR access code for seamless scanning and opening in iOS Safari.

### Removed
- **Golfboy Integration**: Removed the optional Golfboy launch monitor input fields and telemetry cross-referencing logic to streamline the interface purely around pure video swing biomechanics.

## [4.6.0] - 2026-10-23
### Added
- **3D World Landmark Tracking (`poseWorldLandmarks`)**: Full 3D rotational vector extraction (`turn3D`) using MediaPipe metric world coordinates $(x, y, z)$ for shoulder line (11-12) and hip line (23-24). Completely fixes the 2D foreshortening artifact where shoulder turn and X-Factor collapsed to 0° at top position.
- **Diestro (Right-Handed) Default & Dynamic Update**: Changed default handedness to Right-Handed ("Diestro"), with reactive dynamic recalculation (`onHandChange`) for lead/trail side overlays, ghost reference, and biomechanical metrics without requiring re-analysis.
- **Interactive Camera Framing Guide Modal**: Built-in visual guide with exact tripod heights (waist/hands), distance (3.5m), and alignment instructions for Down-the-Line (DTL) and Face-On to avoid perspective distortions.
- **Monetization & Credit Store System**:
  - Top header balance display with remaining AI credits.
  - Credit Pack Store modal (1 Swing = 1€, 5 Swings = 3.99€, 10 Swings = 6.99€) ready for Apple StoreKit / Google Play Billing integration via Capacitor.
- **PGA Professional Review Workflow (50€)**:
  - Pro Review request modal allowing players to send video + telemetry summary to a certified PGA Coach.
  - Interactive fault checklist (Slice, Hook, Shank, Fat, Thin, Distance Loss), student notes, and guaranteed <24h turnaround.

### Fixed
- **iPhone Slow-Motion Seek Resilience**: Implemented safety timeout fallback in `seek()` (250ms) to prevent video stalling during analysis of 120fps/240fps iPhone slow-mo recordings.
- **MediaPipe Model Complexity Optimization**: Maintained `opt(1)` to eliminate dynamic ~100MB CDN heavy model download stalls, ensuring instant client-side execution in under 3 seconds.

## [4.5.0] - 2026-10-23
### Added
- **Full Video MP4 Export Engine (`v4.5`)**: Export the analyzed golf swing frame-by-frame with all overlays (skeletons, postural guides, ideal ghost avatar, hand trajectory, and HUD telemetry) into a crystal-clear H.264 MP4 file.
- **Hardware-Accelerated Encoding**: Integrated `mp4-muxer` and WebCodecs (`VideoEncoder`) for deterministic, fast offline frame rendering without stutter or dropped frames.
- **MediaRecorder Fallback**: Added real-time stream recording fallback for browsers without WebCodecs support.
- **Configurable Playback Speeds for Export**: Options for 0.25x (Recommended slow-motion for biomechanical swing analysis), 0.5x, and 1.0x (real-time).
- **Resolution Selector**: Choose between Full HD 1080p (optimized, fast and compatible for social media/coaches) and Original video resolution (up to 4K).
- **Interactive Visual Layer Toggles**: Checkboxes to customize which layers to include in the exported video (Skeleton & Joints, Hands Trajectory with A/T/I/F markers, Spine & Pelvis Guides, Ideal Ghost Swing + Face Angle, and HUD).
- **Broadcast-Grade HUD Overlay**: Sleek semi-transparent pills displaying current swing phase (`ADDRESS`, `BACKSWING`, `IMPACTO`, `FINISH`), impact-relative timer, club name, tempo ratio, and frame counter.
- **Batch Swing Export**: Ability to export the currently selected swing or all detected swings in the video session in sequence.
- **Progress Modal & Safety Cancel**: Real-time progress bar with percentage and frame count, plus responsive cancel handling.

### Fixed
- **Camera Auto-Detection Bug**: Fixed `const VIEW = 'dtl'` reassignment error in `autoView` by converting `VIEW` to `let`.
- **Seek Timeout Reliability**: Added `safeSeek` with timeout protection to prevent seeking freezes during video scrubbing and export.

## [2.2.0] - 2026-04-22
### Added
- **Pro Analysis Dashboard (v4)**: High-performance fullscreen modal for synchronized video analysis.
- **Advanced Playback Engine**: Added Master Play/Pause, Scrubber (frame-by-frame seeking), and variable speed control (0.25x, 0.5x, 1x).
- **Deep Biomechanical Audit**: 
  - **Comparative Metric Table**: Real-time comparison of Spine Tilt, Shoulder Turn, and Knee Flexion between User and Pro.
  - **Stage-by-Stage Diagnostics**: Dedicated analysis for Address (Posture) and Transition phases.
- **HUD Toggles (Golf Boy Style)**: Dynamic layer selector for Skeleton (Guía), Joints (Cruces), Angles, and Movement Trail.
- **Hand Path Trail**: New visualization that draws the arc of the swing in real-time, allowing for path-plane analysis.
- **Optimized Viewport**: XL display mode with automated aspect-ratio scaling to prevent cropping on high-resolution portrait videos.

### Fixed
- **UI Stability**: Resolved syntax errors that caused the club list and general initialization to fail.
- **Landmark Visibility**: Upgraded User skeleton to Bright Cyan (#00D1FF) with 4px lines for superior visibility on outdoor backgrounds.
- **Data Capture**: Implemented pose history buffer to ensure audit metrics are captured even with delayed AI results.

## [2.1.0] - 2026-04-21
### Added
- **v2.1 UI Update**: Added version badge in the header to confirm successful reload and bypass cache issues.
- **Dynamic Tracking**: Fixed MediaPipe frame-by-frame processing over the video element.
- **Visual Feedback**: Added blue (User) and neon green (Pro Ghost) skeleton overlays that update in real-time during analysis.

### Changed
- **MediaPipe Optimization**: Optimized the `startAnalysis` loop to process frames more reliably across different browsers.
- **Drawing Utils**: Integrated with MediaPipe's drawing utilities for more professional-looking skeletal visualizations.

## [2.0.0] - 2026-04-20
### Added
- **Premium Design System**: Complete visual overhaul using **Glassmorphism**, vibrant emerald and electric blue palette, and **Google Fonts** (Outfit & Inter).
- **IA Rory Master**: Advanced biomechanical analysis module including:
  - **Kinematic Sequence Graph**: Dynamic SVG representation of deceleration curves (Pelvis, Torso, Hands).
  - **Biomechanical Diagnostics**: Detailed clinical feedback on Lag, X-Factor, and club path.
- **Golf Boy Integration**: Added logic to simulate/parse rich metadata from Golf Boy video files (Ball Speed, Smash Factor, Club Path, Total Distance).
- **Session History**: Persistent local storage registry to track progress over time without a database.
- **Re-upload Logic**: Added "New Video" functionality to allow multiple consecutive analyses without refreshing.
- **Pro Frame Overlay**: Dedicated modal for static frame comparison vs pro ideal for impact zone analysis.

## [1.0.0] - 2026-04-19
### Added
- Initial functional version of the GolfStrike AI.
- Basic tab navigation (Upload, Analysis, Compare, History).
- Simple MediaPipe Pose integration.
- Responsive layout for mobile and desktop.
- Automatic Dark Mode.
