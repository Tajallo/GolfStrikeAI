# GolfStrike AI

Aplicación web para medir el tempo y la postura del swing de golf a partir de vídeos a cámara lenta. Funciona en el navegador, sin instalar nada. Proyecto de uso personal, no comercial.

[Abrir la app](https://tajallo.github.io/GolfStrikeAI/) · [Guía de grabación](https://tajallo.github.io/GolfStrikeAI/landing.html) · [Cambios](CHANGELOG.md) (versión 6.0.0) · [Documentación técnica](DOCUMENTACION.md)

## Qué hace

- Detecta a la persona con MediaPipe Pose y localiza inicio, top, impacto y final. Las fases se pueden corregir a mano.
- Comprueba el encuadre con la cámara antes de grabar: cuerpo entero, distancia, vista, móvil recto y bola, con avisos por voz.
- Calcula el tempo con su margen y las medidas de postura.
- Busca la bola en el vídeo y, si la ve, fija el impacto cuando sale. Si no, lo estima con las manos.
- Dibuja la salida de la bola y el paso de la cabeza del palo por el impacto, cuando se distinguen en el vídeo.
- Compara dos cámaras: de frente y desde atrás.
- Exporta vídeo e imágenes y guarda swings en el navegador.
- Sirve para zurdos y diestros.

## Qué no hace

- **No sustituye a un monitor.** De frente y a 240 fps estima la velocidad y la salida de la bola, sin contrastar. Velocidad exacta, smash, spin y lanzamiento necesitan un monitor. Si escribes sus datos, la app calcula el vuelo.
- **No graba.** El navegador no llega a 240 fps, así que se graba con la app Cámara. «Comprobar encuadre» solo ayuda a colocar el móvil.
- **No reconstruye el swing en 3D** ni sincroniza los relojes de los móviles.
- De frente, los giros de hombros y caderas, el brazo guía y la rodilla al inicio son orientativos.
- El inicio de sesión, los créditos y la revisión del profesor son simulados.

## Instalarla en el iPhone

1. Abre la web en Safari.
2. Pulsa Compartir → **Añadir a pantalla de inicio** y deja activado «Abrir como app web» si aparece.
3. Ábrela desde el icono y analiza el swing de ejemplo una vez con wifi. Así quedan guardadas las librerías y podrás usarla sin conexión.

Las versiones nuevas se descargan solas al abrirla con conexión.

## Cómo grabar

| Móvil | Distancia | Altura de la lente | Posición |
|---|---|---|---|
| De frente | 3,5–4 m | 1,1 m | Mirando al pecho, a 90° de la línea de tiro |
| Desde atrás | 3,5–4 m | 1 m | En la línea de las manos, apuntando al objetivo |

Pulsa **Comprobar encuadre** en la app con el móvil ya en el trípode y espera al aviso «Todo listo». Necesita permiso de cámara y abrir la web por https (o en `localhost`).

Móvil en vertical, en trípode, nivelado y con la lente 1×. Deben verse la cabeza, los pies, las manos en el top y la bola.

**iPhone:** Ajustes → Cámara → Formatos → Alta eficiencia. Después, Grabar a cámara lenta → 1080p a 240 fps. Graba con la app Cámara, a pleno sol y con enfoque y exposición bloqueados.

**Dos móviles:** graba un golpe por vídeo, junta los originales con AirDrop y elígelos a la vez. El impacto es la referencia común, así que no hace falta empezar a grabar al mismo tiempo.

## Precisión del tempo

En 56 clips de profesionales con las fases marcadas a mano, el error mediano es de 0,49. Es algo optimista, porque casi todos esos clips se usaron también para ajustar el cálculo. El tempo de referencia es 2,7–4,5, con 3,4 de mediana.

## Privacidad

El vídeo se analiza en el dispositivo y no se sube a ningún servidor. La página descarga de internet MediaPipe, mp4-muxer y la tipografía, y las guarda para poder usarla después sin conexión.

## Uso en local

```
python -m http.server 8000
```

Abre `http://localhost:8000`. GitHub Pages publica la rama `main` con cada push.

## Créditos

- [MediaPipe Pose](https://github.com/google-ai-edge/mediapipe)
- [GolfDB](https://github.com/wmcnally/golfdb), McNally et al., 2019. Licencia CC BY-NC 4.0, solo uso no comercial.
