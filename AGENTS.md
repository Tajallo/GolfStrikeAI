# Instrucciones para la IA que continúe este proyecto

Lee [DOCUMENTACION.md](DOCUMENTACION.md) antes de tocar nada: explica la arquitectura, los algoritmos, cómo se ha comprobado cada cosa y qué falta.

Reglas del proyecto:

- Responde en español. El usuario es zurdo, practica al aire libre y usa la app a título personal.
- **No inventes medidas.** Si un dato no se mide, muestra `--` o márcalo como típico, orientativo o estimado. Un vídeo del cuerpo no mide la bola ni el palo.
- La app es un solo archivo, `index.html`, sin compilación. Edítalo directamente y conserva UTF-8 y los finales de línea CRLF.
- No ejecutes los scripts de `tools_and_scripts/`: son parches antiguos de un solo uso y romperían la versión actual.
- Si cambias `tempoPoints()`, repite la validación descrita en la documentación.
- No hagas commit ni push sin que lo pida: un push a `main` publica la web.
- Anota los cambios en `CHANGELOG.md`. Si cambias distancias o ajustes de cámara, actualiza a la vez la app, `landing.html` y `README.md`.
