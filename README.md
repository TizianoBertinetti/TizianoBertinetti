### Hola, soy Tiziano 👋

Desarrollador de Santa Fe, Argentina. Trabajo con agentes de IA (Claude Code, Gemini) como parte central de cómo
programo: parto de una especificación, divido el trabajo en tareas chicas, reviso cada cambio y lo sostengo con tests
y CI.

## Proyectos

| | Qué es | Stack |
|---|---|---|
| **[Streamer Hub](https://github.com/TizianoBertinetti/streamer-hub)** | Suite de escritorio para streamers: chat unificado de Kick, Twitch, YouTube y TikTok, overlays para OBS, texto a voz, clips automáticos y personajes con IA. Reescrita de Python + Node a un solo ejecutable en Rust. | Rust · Tokio · CreamUI |
| **[Relay oficial de Kick](https://github.com/TizianoBertinetti/streamer-hub/tree/master/relay)** | El puente entre la API oficial de Kick y Streamer Hub, con un panel web e historial de streams resumido con IA. Hecho con especificaciones primero y un agente: [cómo se construyó](https://github.com/TizianoBertinetti/streamer-hub/blob/master/relay/docs/como-se-construyo.md). | TypeScript · Cloudflare Workers · Next.js · Claude API |
| **[Castly](https://github.com/TizianoBertinetti/castly)** | Navegador para Android que detecta el video de una página y lo manda al Smart TV por DLNA, sin Chromecast. Servidor, descubrimiento y remux de HLS a MPEG-TS propios. | Kotlin · Jetpack Compose |
| **[Mic Relay](https://github.com/TizianoBertinetti/mic-relay)** | El celular como micrófono, webcam y parlante de la PC, con un protocolo propio cifrado y video H.264 por hardware hasta 4K. | Kotlin · Rust |
| **[Modshelf](https://github.com/TizianoBertinetti/modshelf)** | Organizador de mods de Los Sims 4: lee y escribe el formato binario de los paquetes, combina archivos y resuelve conflictos, con deshacer verificado. | Rust · Tauri |

## Cómo trabajo con IA

- **Especificación primero.** Antes del código, un documento con qué se hace, qué no y cuándo está terminado.
- **Tareas chicas y revisadas.** El agente propone; yo decido el alcance, pruebo con datos reales y apruebo cada commit.
- **Tests y CI como condición** para aceptar código generado, en todos los proyectos.
- **Seguridad desde el diseño:** secretos fuera del código, cifrado de claves de terceros y validación de todo lo que
  llega de afuera.

## Stack

Kotlin · Rust · TypeScript · Python · JavaScript/Node — Android · Jetpack Compose · Tauri · Next.js · Cloudflare
Workers — TCP/UDP · WebSockets · DLNA/UPnP — GitHub Actions
