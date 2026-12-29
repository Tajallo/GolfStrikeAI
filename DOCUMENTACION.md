# Documentación técnica de GolfStrike AI

Estado a 29 de diciembre de 2026, versión 6.0.0. Pensada para que otra persona u otra IA pueda continuar sin más contexto.

## 1. Qué es

Web que mide el tempo y la postura del swing a partir de vídeos a cámara lenta. Todo se calcula en el navegador y el vídeo no se sube. Uso personal, no comercial.

El objetivo inicial era acercarse a un TrackMan. La conclusión del análisis fue que un vídeo del cuerpo no puede medir la bola ni el palo. Por eso la app mide el cuerpo, y los datos de bola se escriben a mano desde un monitor.

## 2. Archivos

| Archivo | Contenido |
|---|---|
| `index.html` | Toda la app: estilos, marcado y JavaScript |
| `landing.html` | Web de presentación y guía de grabación |
| `demo_swing.mp4` | Swing de ejemplo, desde atrás, jugador zurdo |
| `README.md`, `CHANGELOG.md` | Resumen y cambios |
| `AGENTS.md` | Reglas breves para la IA que continúe |
| `manifest.webmanifest`, `icons/` | Nombre, icono y pantalla completa al instalarla |
| `sw.js` | Uso sin conexión: la app se pide primero a la red, sin caché del navegador; las librerías, a la copia guardada. **En cada publicación hay que subir `APP_VERSION` en `index.html`**: con ese número la app instalada sabe que hay versión nueva |
| `404.html` | Redirección a la app |
| `.github/workflows/deploy.yml` | Publica la carpeta entera en GitHub Pages con cada push a `main` |
| `tools_and_scripts/`, `codigo ccs styles…txt` | Restos de versiones anteriores. No se usan |

En el equipo del usuario, fuera del repositorio o ignorados por git:

- `MySwing/` y `ExampleSwing/`: vídeos de prueba (unos 3,4 GB).
- `../archive_legacy/`: copias anteriores de la app (5.9.5 y 5.9.6), la web y el README.
- `../tools_and_scripts/validacion_tempo/`: validación del tempo (apartado 8).

## 3. Ejecutar

```
python -m http.server 8000
```

No hay dependencias que instalar ni compilación. Desde internet se cargan MediaPipe Pose `0.5.1675469404` y `mp4-muxer` `5.2.2` (jsDelivr) y la tipografía Geist (Google Fonts). Todas llevan versión fija, porque `sw.js` las guarda sin caducidad: si cambias una, cambia su URL. Si añades otro dominio, inclúyelo en `HOSTS`.

La cámara y la exportación necesitan https o `localhost`.

## 4. Recorrido de un análisis

1. `handleSmartUpload()` recibe de uno a tres vídeos y les asigna una vista.
2. `analyzeInternal()` lee los tiempos reales de cada fotograma con `readVideoTiming()`, que interpreta el MP4/MOV. `FPS` queda entre 10 y 120.
3. **Búsqueda:** una pasada cada 0,1 s localiza subidas y bajadas de manos. Se descartan bajadas de más de 1 s en vídeo a velocidad real.
4. **Medición:** `grab()` recorre cada swing y guarda los 33 puntos del cuerpo por fotograma, suavizados.
5. `phases()` estima las fases y `tempoPoints()` afina el top y el inicio.
6. `autoView()` decide la vista: de frente si el ancho de hombros supera 0,5 torsos.
7. `refineImpact()` busca la bola en el top y en la colocación, donde el palo puede taparla, y fija el impacto en el último fotograma en que sigue en su sitio. Si no la ve, vale la estimación por las manos.
8. `metrics()` calcula las medidas y `render()` las muestra.

Con dos o tres cámaras, `analyzeDual()` repite el proceso por vídeo. Los swings se emparejan por orden y coinciden en el impacto. No hay sincronización por reloj ni por sonido, ni reconstrucción 3D.

## 5. Datos en memoria

| Variable | Contenido |
|---|---|
| `F` | Puntos del cuerpo del swing activo: `F[fotograma][punto] = {x, y, z, v, w}` en píxeles |
| `PH` | Fases, en índices de `F`: `ad` colocación, `tk` inicio de la subida, `top`, `im` impacto, `fin` final |
| `PH.tp` | Resultado de `tempoPoints()` con decimales: `{tk, top, r}` |
| `PH.TL` | Largo del torso en píxeles. Es la unidad de casi todas las distancias («torsos») |
| `PH.slowF`, `PH.cap` | Factor de cámara lenta y fps de captura |
| `PH.trace` | `{ball,club}`: puntos vistos `P[{t,x,y,f}]` en píxeles del vídeo; `f` es el fotograma analizado. `null` si no se ven |
| `PH.vball` | Velocidad y salida estimadas de frente. Nunca alimenta `LM` ni el vuelo |
| `PH.imBall` | `true` si el impacto se fijó con la bola |
| `PH.measured` | Datos escritos desde el monitor |
| `M` | Medidas: `{id, l, val, u, ok, d, st, tip}`; `st` es `ok`, `warn`, `bad` o `info` |
| `SW` | Todos los swings del vídeo. `pick(i)` cambia el activo |
| `DATA` | Swings por vista, para el modo de dos cámaras |
| `OFF` | Segundo del vídeo en que empieza `F` |

`sides()` traduce brazo y pierna guía según la mano: en un zurdo, la guía es la derecha.

En `localStorage`: `swingHist` (30 últimos guardados), `swingCredits`, `golfStrikeUser` e `impD2` (correcciones manuales del impacto, que ajustan las estimaciones siguientes).

## 6. Algoritmos y sus valores

**Tempo, `tempoPoints()`.** D es la duración de la bajada.

- Suavizado gaussiano de D/12.
- Top: punto medio entre los dos cruces situados 0,1 torsos por debajo del punto más alto de las manos, más 0,13·D.
- Inicio: último instante con las manos quietas durante 0,4·D, buscado en 8·D, menos 0,46·D. «Quietas» es moverse menos de 0,03 torsos o de 1,2 veces el mínimo observado.
- El margen que se muestra (`tempoErr`) combina 0,4 por el inicio y un fotograma de duda en el top y el impacto.
- Referencia: 2,7–4,5, mediana 3,4. Son los percentiles 10 y 90 de 642 swings profesionales a cámara lenta de GolfDB.

**Medidas de postura, `metrics()`.** Los rangos de columna, postura y cabeza se ajustaron con 28 clips de frente y 28 desde atrás. Los demás son los que traía la app y no están contrastados.

De frente, `kAd`, `arm`, `sh`, `hp` y `xf` son solo orientativos: en los clips de profesionales el brazo guía salía entre 97° y 170°.

**Bola, `detectBallInVideo()`.** Busca manchas blancas, amarillas o naranjas, redondas y del tamaño esperado cerca del suelo. Falla con bolas de otros colores o fondos claros.

**Vuelo, `simulateBallFlight()`.** Integra resistencia y sustentación con coeficientes ajustados a las medias PGA Tour de TrackMan; los palos comprobados quedan a ±4 % de carry. Si falta el spin usa el típico del palo y lo indica. El rodado es una aproximación sin contrastar.

**Trazado, `traceShot()`.** Se ejecuta después de `refineImpact()` y solo si el impacto se fijó con la bola. Lee todos los fotogramas reales (`SRC.pts`) alrededor del impacto.
- *Desde atrás, `trackBallAway()`*: diferencia con ±3 fotogramas, manchas pequeñas y búsqueda por haces de una pista suave que se aleja y se encoge. Mínimo 9 puntos.
- *De frente, `trackBallAcross()`*: busca por color una recta de 3 o más puntos que salga del sitio de la bola en el instante del impacto. Con el diámetro de la bola (42,67 mm) como regla estima la velocidad; sin contrastar.
- *Palo, `trackClub()`*: desde las manos, la línea de píxeles en movimiento más larga; su extremo es la cabeza. Válido unas centésimas antes y después del impacto. Es 2D.

**Comprobar encuadre, `openLiveCheck()` y `checkFrame()`.** Usa `getUserMedia`, la misma instancia de MediaPipe y el sensor de movimiento. Límites: altura del cuerpo entre el 24 % y el 55 % de la imagen, giro de hasta 2,5° e inclinación de hasta 8°. La bola debe aparecer en el mismo sitio en 3 de 5 intentos.

## 7. Superposición y profesionales

- **«Swing ideal»** (Qué se dibuja → Swing ideal): dibuja en verde un muñeco con palo, escalado al jugador y ajustado a sus fases. Funciones `ghostDims()`, `ghostPts()` y `drawGhost()`. También se puede incluir al exportar.
- **No procede de ningún profesional.** Son ángulos genéricos escritos a mano en `GK` (de frente) y `GKD` (desde atrás), con cuatro posiciones por movimiento y sin validar. Por eso está desactivado al abrir la app y no influye en las medidas.
- **Pestaña «Profesionales»:** compara solo el tempo con la mediana de siete jugadores (`PROS`). No superpone su swing.

Para superponer un profesional real haría falta extraer los puntos de un vídeo suyo con la misma vista, adaptarlos a la mano y las proporciones del usuario y alinearlos por fases. `PH` y `ghostPts()` ya dan la base. Hay que respetar los derechos del vídeo.

## 8. Qué se ha comprobado

| Prueba | Resultado |
|---|---|
| Tempo en la app, 56 clips de GolfDB | Error mediano 0,49 (antes 1,32); percentil 90, 1,31 |
| Tempo con `validar.py` | Error mediano 0,50; percentil 90, 1,49 |
| Repetibilidad, vídeos propios medidos 3 veces | Diferencia máxima 0,29 |
| Vuelo, hierro 7 a 120 mph y 16,3° | Unas 170 yd de carry (TrackMan: 172) |
| Encuadre | Vista y bola correctas en 6 vídeos, simulando la cámara |
| Guardar y exportar MP4 | Funcionan en Chromium de escritorio |
| Trazado desde atrás con hierro, 4 vídeos | Bola con 37-38 puntos (unos 0,2 s) y palo con 10-13 |
| Trazado de frente con hierro, 3 vídeos | Bola con 4-5 puntos y palo con 8-13 |
| Trazado con madera o driver, 3 vídeos | No se dibuja la bola: de frente sale en solo 1 o 2 fotogramas y desde atrás no se reconoce |
| Velocidad de bola de frente | Entre 100 y 114 mph en 3 vídeos; el mismo vídeo dio 103 y 112 según el punto de partida. Sin contrastar |

Los parámetros del tempo se ajustaron con 48 de esos 56 clips, así que el error real será algo mayor. Los clips son de 160 px.

Para repetir la validación, desde la carpeta que contiene el repositorio (necesita `numpy`):

```
python tools_and_scripts/validacion_tempo/validar.py
```

El script contiene una copia en Python de `tempoPoints()`. Si cambias una, cambia la otra.

**Sin comprobar:** un iPhone real (permisos, voz, sensor, exportación), Safari, un golpe comparado con un monitor y el modo de tres cámaras.

## 9. Problemas conocidos

- Dos vídeos de abril (terminados en `063935000` y `063947000`) dan un tempo de 7,3 y 7,5. En uno, el palo está lejos de la bola poco antes de empezar: puede que se cuente un movimiento previo.
- Comparación con Rory (`RORY`, `CMP`, `roryRows`, `drawShareCard` en `index.html`): mediana y rango de 6 tomas de `ExampleSwing/RORY MCILROY`, solo con hierros. El tempo es el de GolfDB (2,87), porque los clips no siempre empiezan antes de la subida; medido en ellos sale 2,3-2,6 desde atrás y 3,0-3,4 de frente. El brazo guía se excluye: variaba entre 122° y 164°. «Parecido» = dentro de su rango más el margen de `CMP`.
- Lectura de fotogramas en iPhone: `wakeVideo`, `seekFrame`, `sendFrame` y `probeVideo` en `index.html`. Solo cambian algo si `IOS` es verdadero; en el ordenador se puede forzar desde la consola con `IOS=true;VIA='lienzo'`. El 29-12-2026 un iPhone 12 no detectó a nadie en `20261120_104554000_iOS.MOV`, que en el ordenador sí funciona. La corrección está probada solo en Chromium.
- Los iPhone probados graban unos 178 fps de media en modo 240: faltan fotogramas. La app usa los tiempos reales, pero baja la precisión.
- El análisis tarda: unos 3 minutos para un vídeo de 48 s. El trazado añade unos 10-15 s por swing en el ordenador.
- Trazado (`traceShot`): depende de que `refineImpact()` reconozca la bola. Con madera o driver falla casi siempre.
- Inicio de sesión, compra de créditos y revisión del profesor son simulados. Con 0 créditos, la app pide «comprar» más, sin cobrar.
- Queda código heredado: `drawInVideoStrobeEffect()` está desactivada (`opts.strobe` a 0) porque dibujaba una estela de palo simulada, y varias funciones de ventanas están definidas dos veces.
- La superposición «Swing ideal» sigue mal los brazos en el top visto desde atrás.

## 10. Siguientes pasos recomendados

1. Probar en el iPhone «Comprobar encuadre» y un análisis completo.
2. Quitar créditos, inicio de sesión y revisión del profesor: sobran en un uso personal.
3. Reunir 10 swings a 240 fps, 5 grabados con dos cámaras y las fases de 5 revisadas a mano.
4. Resolver los dos vídeos con tempo raro.
5. Importar datos del monitor cuando se compre. Se recomendó un FlightScope Mevo Gen 2, pendiente de confirmar precio, exportación y rendimiento con zurdos.
6. Comparar 30–50 golpes con un TrackMan u otro monitor.
7. Superponer un swing profesional real (apartado 7).
8. Reconstrucción 3D con dos cámaras calibradas y sincronizadas.

## 11. Licencias

- GolfDB (McNally et al., 2019): CC BY-NC 4.0, **solo uso no comercial**. Afecta a la pestaña «Profesionales», los rangos ajustados y los datos de validación. No incluyas sus vídeos en el repositorio.
- El proyecto no tiene archivo de licencia propio.
