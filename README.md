# ⛳ GolfStrike AI · 3D Swing Radar & Launch Monitor

> **GolfStrike AI** es un sistema inteligente de telemetría y análisis biomecánico de swing de golf para iPhone, iPad, Android y Web. Utiliza visión por computador avanzada e inteligencia artificial (MediaPipe Pose) junto con balística aerodinámica 3D para medir velocidades, distancias, compresión e impacto sin necesidad de hardware externo ni sensores costosos.

[![Deploy to GitHub Pages](https://github.com/Tajallo/GolfStrikeAI/actions/workflows/deploy.yml/badge.svg)](https://tajallo.github.io/GolfStrikeAI/)
[![Version](https://img.shields.io/badge/version-5.5.0-brightgreen.svg)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/platform-iOS%20%7C%20Android%20%7C%20Web%20PWA-blue.svg)](https://tajallo.github.io/GolfStrikeAI/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

---

## 🚀 Características Principales

### 1. Launch Monitor Balístico 3D (Estilo TrackMan / Golfboy)
* **Distancia Total y Carry**: Simulación aerodinámica con ecuación de sustentación de Magnus y resistencia cuadrática de Reynolds ($C_D$ y $C_L$).
* **Métricas Clave de Salida**: Ball Speed, Club Speed, Smash Factor, Launch Angle, Launch Direction (con prefijo $L$ para zurdos y $R$ para diestros), Apex (altura máxima) y tiempo de vuelo.
* **Estela Estroboscópica (Strobe Club Path)**: Cronofotografía multi-frame compuesta de 15 posiciones de la cabeza del palo barriendo la alfombrilla/césped hacia la bola.

### 2. Soporte Multi-Cámara Simultáneo (1, 2 o hasta 3 Móviles a la vez)
* 👤 **Cámara 1 (Frente / Face-on)**: Biomecánica corporal completa (hombros a 90°, caderas a 45°, X-Factor y sway).
* 🏌️ **Cámara 2 (Atrás / DTL)**: Plano del swing (shaft plane), postura de columna y detección de *Early Extension* de pelvis.
* 🎯 **Cámara 3 (Impacto Golfboy)**: Zoom a la bola/alfombrilla para análisis óptico de impacto a 240 fps.
* **Subida Inteligente en 1 Toque**: Selecciona 1, 2 o 3 vídeos a la vez de tu galería fotográfica. La IA clasifica y sincroniza automáticamente las vistas.
* **Conmutador Rápido de Cámaras**: Alterna entre las perspectivas de vídeo en tiempo real sin perder el fotograma del swing ni los trazadores.

### 3. Los 5 Pilares de Experiencia
1. **01. Auto-Record**: Detección manos libres de colocación en el Address.
2. **02. Ajustes Pro de Cámara**: 240 fps en cámara lenta, selección de bola real vs bola de red/espuma con compensación a vuelo real, y altura de tee.
3. **03. Tira de Fotogramas Clave**: Secuencia congelada de 4 fases (Address ➔ Top ➔ Impacto ➔ Finish) exportable en alta definición.
4. **04. Comparador Pro Tour**: Comparación lado a lado y superposición con leyendas del PGA Tour (Phil Mickelson para Zurdos, Rory McIlroy, Tiger Woods y Jon Rahm).
5. **05. Ficha Social Share**: Generador de tarjeta gráfica vertical optimizada para Instagram Stories y compartir directo por WhatsApp.

### 4. Autenticación y Perfil en la Nube
* **Sign In with Apple ()** oficial y **Google Sign In**.
* Menú de perfil de usuario, créditos IA y sincronización de sesiones.

---

## 🏌️ Configuración y Calibración
1. **Zurdos y Diestros**: Soporte nativo para jugadores zurdos (orientación de vectores y palo calibrada).
2. **Palos soportados**: Driver, Maderas de calle, Híbridos, Hierros (2 al 9) y Wedges (PW, GW, SW, LW).

---

## 📄 Licencia y Créditos
Desarrollado con MediaPipe Pose, Canvas 2D/3D y Vanilla JavaScript.
© 2026 GolfStrike AI Team.
