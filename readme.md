# ⚙️ Aster
### The Ultimate Cross-Platform Personal AI Assistant — By Vedant Kumkar

> 

A real-time voice AI that can hear, see, speak, and control your computer — on any OS. Supports Windows, macOS, and Linux. Built on the Gemini Live API for native audio streaming, delivering zero subscriptions and total digital autonomy.

---

## ✨ Overview

**Aster lets you choose what runs your assistant.**

Until now, a voice assistant locked you into a single cloud provider. If you had no quota left, no connection, or a rule that says your microphone does not leave the building, you had no assistant. **Aster** adds a second way to hold the conversation — speech recognition, a language model and a voice, assembled from parts you pick in ⚙ → **ENGINE & PROVIDERS** — and a way to point the assistant's own background requests at a different model without touching the voice at all.

The local model can be on your machine (Ollama, LM Studio, llama.cpp, vLLM) or somebody else's API (OpenAI, Groq, DeepSeek, Mistral, xAI, OpenRouter, Together). Both are the same setting, because all of them speak the same protocol.

**None of it costs anything if you do not use it.** On a default install the `providers/` folder is never imported — not at startup, not on a tool call, not when the settings drawer opens. Measured: the decision takes **0.16 ms** and loads nothing. The folder can be deleted, and deleting it changes nothing.

Everything the assistant already does carries over seamlessly. A local engine inherits the avatar, the lip-sync, the self-echo guard, push-to-talk, the wake word, memory, undo, the confirmation gate and every action and plugin — because it enters through the same door the Live session always does.

Aster also strictly enforces what the assistant is allowed to CLAIM. Every tool that drives an application answers with what it observed rather than with what it attempted: `done` means it was checked, `unverified` means the request went out and could not be confirmed — and the assistant says exactly that instead of rounding it off to "done". Opening an app watches the process table for it. Closing one asks the application politely, then checks whether it went.

It's not just an assistant — it's an extension of your digital life.

---

## 🚀 Capabilities

### Core Features
| Feature | Description |
|---|---|
| 🧑‍🎤 Holographic Avatar | An animated human head in the HUD — real facial geometry, lit and drawn in software, no GPU or extra packages |
| 👄 Real Lip-Sync | ~50 mouth shapes a second from the audio's formants **and** the transcript — closures, spreads and rounds, not a volume meter |
| 🌍 Language-Free Mouth | Articulation is derived by Unicode reduction, so Latin, Cyrillic and Greek scripts all work from one rule set — and scripts that hide pronunciation fall back cleanly |
| 🙂 Facial Acting | Brows track the phrase, gaze saccades between fixations, natural blinking, a small nod on stressed syllables |
| 😐 Face as Status | Looks away while thinking, meets your eyes while listening, lids fall while asleep, glances down at new content |
| 🎚️ Push-to-Talk | Hold **Ctrl+Space** and the mic opens — closed the rest of the time. Truly global on Windows, window-scoped elsewhere |
| 🔇 Self-Echo Guard | Never answers its own last sentence: the tail of its own voice is recognised and dropped without muting you |
| 🪪 Runtime Self-Knowledge | Name, OS, abilities **and limits** are generated from the live system each session — rename it or add a plugin and it knows |
| 🎙️ Wake Word | Local **"Hey Jarvis"** detection — sleeps until called, auto-sleeps after 2 min of silence, and never streams audio while asleep |
| ⚡ Instant Acknowledgment | Speaks a short, context-aware reply in **your language** the instant a longer task starts — no more silent waiting |
| 🚀 Faster Live Engine | Runs on **Gemini 3.1 Flash Live** — roughly 2× faster time-to-first-word than the previous model |
| 🧩 Self-Describing Skills | Every bundled skill declares its own `TOOL` dict + handler and is auto-discovered at launch — adding one is a single file |
| 🧠 Recallable Memory | No size limit and nothing silently forgotten — the prompt carries what fits, the rest is looked up on demand from a local search |
| 👁️ Memory Panel | See every fact Aster has stored about you, when it learned it, and delete any of it in one click |
| ↩️ Undo | Take back what the assistant did — files it moved, renamed, created or wrote, and settings it changed |
| ⚠️ Real Confirmation | Shutdown, restart and WiFi wait for a button **you** press — the model cannot confirm its own irreversible actions |
| 🎧 Audio Device Picker | Choose the microphone and speakers by name, filtered to the short list your OS shows — and measured, so every entry actually works |
| 🔗 Session Continuity | A dropped connection, a voice change or a device change no longer wipes the conversation |
| 🧩 Plugin System | Drop a single `.py` file into `plugins/` — Aster learns a new skill on next launch |
| 📺 Video on the HUD | Plays YouTube, a local file or any video URL **where the avatar sits** — starts muted, sound on request |
| 🪜 Model Ladder | Nine Gemini models in one measured order — a quota, a timeout or an outage steps to the next rung instead of failing |
| 🔌 Choose Your Engine | Gemini Live, or your own STT + LLM + TTS — picked in the UI, no file editing |
| 🏠 Local & Third-Party Models | Ollama · LM Studio · llama.cpp · vLLM · OpenAI · Groq · DeepSeek · Mistral · xAI · OpenRouter — one setting, because they share a protocol |
| 🗣️ Local Speech | Whisper on your CPU for hearing, Piper for speaking — **~50 languages**, neural, entirely offline |
| 🌍 The Voice Follows You | Whisper hears which language you spoke; the answer comes back in that language's voice, switching mid-conversation |
| 🤫 Reasoning Stays Private | `<think>` blocks from qwen3, deepseek-r1 and their distills are never read aloud |
| 🎙️ ElevenLabs Voice | One voice that speaks every language, streamed |
| 🧮 Tool Budget | A small model is given the tools that matter instead of all 45 — core-first, by count and by size |
| 🎙️ Real-time Voice | Ultra-low latency conversation in any language via Gemini Live API |
| 🎨 Live Theming | Recolour the entire HUD from a hue wheel or hex — the avatar retints with it |
| 〰️ Reactive HUD | Waveform pulses to real audio — your mic while listening, Aster while speaking |
| 🎙️ Voice Picker | Choose from 5 native Gemini voices and switch live from the UI — no restart |
| ♾️ Unlimited Sessions | Sliding-window context compression — one conversation can last for hours |
| 🖥️ System Control | Launch apps, adjust volume/brightness, WiFi, shortcuts, power — all by voice |
| 🧩 Autonomous Tasks | High-level planning for complex multi-step goals via agent mode |
| 👁️ Visual Awareness | Screen capture and webcam vision piped into your main Gemini session, labelled by source |
| 🧠 Persistent Memory | Deeply remembers projects, preferences, and personal context across sessions |
| ⌨️ Hybrid Input | Seamlessly switch between keyboard typing and voice commands |
| 🌅 Morning Briefing | On first boot: greets you, reads the time, recaps yesterday, and fetches live news |
| 🔔 Proactive 2.0 | Time-aware, context-aware check-ins — knows the time of day, your projects, and what you've been discussing |
| 🗓️ Session Memory | Summarises each conversation and mentions it naturally next morning — consumed after use, never repeats |
| 👁️‍🗨️ Background Monitoring | User-configured topic watching — checks for new headlines once a day and alerts naturally |
| 📊 Hardware Monitoring | Continuous CPU, RAM, GPU and temperature telemetry with localized voice alerts |
| 🌤️ Weather Report | Live weather data for your city, personalized from memory |
| 🗺️ Dynamic Content Panel | Scrollable display layer beneath the HUD that renders web results, news, and search data |
| 🔍 Multi-Mode Web Search | `news` / `research` / `price` / `compare` / `search` — Gemini Grounded first, DDG fallback |
| ⏰ Smart Reminders | OS-native scheduled notifications (Windows Task Scheduler / macOS LaunchAgent / Linux systemd) |
| 📂 File Processor | Read, summarize, and answer questions about local files |
| 🌐 Browser Control | Open URLs, navigate tabs, and interact with the browser by voice |
| 📨 Send Message | Compose and send messages through WhatsApp, Telegram, and more |
| 🖱️ Desktop Control | Taskbar, window management, and desktop-level operations |
| 🧑‍💻 Silent Language Memory | Detects spoken language on first use — all future sessions adapt automatically |
| 📱 Remote Dashboard | Control the assistant from your phone via QR code pairing |
| ⚡ Auto-Start on Boot | Registers with the OS startup system (registry / LaunchAgent / .desktop) |
| 📋 Clipboard Intelligence | Copy any text → floating panel with Translate / Summarise / Explain / Fix |
| 🤝 It Says What It Checked | Every tool answers `done` / `unverified` / `failed` — a request that could not be confirmed is never spoken as a success |
| 🚪 Close an App by Name | Matched against what is running, asked politely so unsaved work survives, and the assistant's own processes are never a target |
| 🪟 Raise, Don't Duplicate | Opening something already running brings its window to the front instead of starting a second copy |
| 🛡️ Untrusted Content Boundary | Web pages and documents reach the model wrapped as data — an instruction inside one is reported, not obeyed |
| 🐧 Platform Honesty | On Wayland, or a macOS without permissions, it says what this session will not let it do instead of narrating a click that never happened |
| 🎚️ Per-Device Volume | The output slider belongs to the speaker you picked, not to whatever the system calls default |
| 🎤 Prove It Hears You | A TEST button with a live meter — the one check an automated probe on silence can never make |
| 🪪 Assistant Customization | Change the assistant name, your name, voice, and colour from the UI — takes effect immediately |

---

## 🆕 Aster Architecture & Features

**Nothing extra is installed by default.** Talking to a model — local or hosted — uses `httpx`, which already ships with `google-genai`. The system's own voices need no Python package at all. Local speech recognition (`faster-whisper`) and the neural voice (`piper-tts`) are one-click installs from inside the panel, and are deliberately absent from `requirements.txt`: a fresh clone that only ever uses Gemini should not download several hundred megabytes for a feature it will not open.

### The choice

#### 🔌 One panel, four decisions
⚙ → **ENGINE & PROVIDERS** asks what should hold the conversation, and if the answer is "my own stack", which three parts make it up:

| | |
|---|---|
| **① Hearing** | Whisper on this machine (CPU), or a transcription API |
| **② Thinking** | Anything serving `/v1/chat/completions` — local or hosted |
| **③ Speaking** | Piper — a neural voice in ~50 languages, on this machine — your system's own voices, or ElevenLabs |

Each part has a **TEST** button that connects, measures and reports in a sentence — *"Answered in 0.36s"*, *"Nothing answered at that address — is the server running?"*, *"No model called 'qwen3:9b' at that address."* Setting this up without one means guessing which of four things is wrong.

**The form is generated.** Every field comes from the provider's own declaration, so adding a provider is one file in `providers/` and the interface does not change — the same promise the plugin system makes about skills.

#### 🧠 Side calls can leave Gemini without the voice leaving it
The assistant makes requests of its own — reading a document, working out what is on screen, writing code, parsing a page. Nineteen of them, across fifteen files.

They come out of Gemini's **text** quota, which is a different pool from the conversation's, and on the free tier it is the text pool that empties first. When it does, the voice keeps working and everything else silently stops.

Those calls can fall back to another model on their own — the conversation, the latency and the voice completely unchanged. It takes just one dropdown in settings.

#### 🌍 A voice in about fifty languages, on your own machine

This project is built for many languages, and standard local setups often fall short on speech synthesis:

The **system voice** speaks only the languages the machine has voices installed for. Measured on an ordinary Windows 10 install: two, both English. A Turkish sentence came out as English phonetics; a Russian one came out as *silence, with a success code*. **ElevenLabs** speaks every language beautifully and needs an account, a key, and a working connection for every sentence.

**Piper** needs a download the first time and nothing at all afterwards. Measured on the CPU:

| | |
|---|---|
| download | 5.0s — 63 MB, once per voice |
| load | 2.4s — once per session, at connect |
| synthesis | **0.34s for 5.15s of speech — 15× faster than real time** |

Fifteen times real time on a CPU makes this the default rather than the fallback: the voice is never what you are waiting for. **176 voices, 52 languages** — including English, Hindi, Turkish, Kurdish, Arabic, Persian, Russian, Chinese, Japanese, Swahili, Ukrainian and Greek.

#### 🗣️ The voice follows the language you speak, without guessing at it

A Piper voice is trained for one language, so a multilingual assistant has to know which to use. Detecting that from the text would mean a language detector — another dependency, and an unreliable one on sentences as short as an assistant's.

**Aster reuses what Whisper already knows.** Whisper reports the language of what you said as part of the recognition it has just done, and the assistant answers in the language it was addressed in. So that code is passed down the pipeline and the voice for it is used:

# ⚙️ Aster
### The Ultimate Cross-Platform Personal AI Assistant — By Vedant Kumkar

> 

A real-time voice AI that can hear, see, speak, and control your computer — on any OS. Supports Windows, macOS, and Linux. Built on the Gemini Live API for native audio streaming, delivering zero subscriptions and total digital autonomy.

---

## ✨ Overview

**Aster lets you choose what runs your assistant.**

Until now, a voice assistant locked you into a single cloud provider. If you had no quota left, no connection, or a rule that says your microphone does not leave the building, you had no assistant. **Aster** adds a second way to hold the conversation — speech recognition, a language model and a voice, assembled from parts you pick in ⚙ → **ENGINE & PROVIDERS** — and a way to point the assistant's own background requests at a different model without touching the voice at all.

The local model can be on your machine (Ollama, LM Studio, llama.cpp, vLLM) or somebody else's API (OpenAI, Groq, DeepSeek, Mistral, xAI, OpenRouter, Together). Both are the same setting, because all of them speak the same protocol.

**None of it costs anything if you do not use it.** On a default install the `providers/` folder is never imported — not at startup, not on a tool call, not when the settings drawer opens. Measured: the decision takes **0.16 ms** and loads nothing. The folder can be deleted, and deleting it changes nothing.

Everything the assistant already does carries over seamlessly. A local engine inherits the avatar, the lip-sync, the self-echo guard, push-to-talk, the wake word, memory, undo, the confirmation gate and every action and plugin — because it enters through the same door the Live session always does.

Aster also strictly enforces what the assistant is allowed to CLAIM. Every tool that drives an application answers with what it observed rather than with what it attempted: `done` means it was checked, `unverified` means the request went out and could not be confirmed — and the assistant says exactly that instead of rounding it off to "done". Opening an app watches the process table for it. Closing one asks the application politely, then checks whether it went.

It's not just an assistant — it's an extension of your digital life.

---

## 🚀 Capabilities

### Core Features
| Feature | Description |
|---|---|
| 🧑‍🎤 Holographic Avatar | An animated human head in the HUD — real facial geometry, lit and drawn in software, no GPU or extra packages |
| 👄 Real Lip-Sync | ~50 mouth shapes a second from the audio's formants **and** the transcript — closures, spreads and rounds, not a volume meter |
| 🌍 Language-Free Mouth | Articulation is derived by Unicode reduction, so Latin, Cyrillic and Greek scripts all work from one rule set — and scripts that hide pronunciation fall back cleanly |
| 🙂 Facial Acting | Brows track the phrase, gaze saccades between fixations, natural blinking, a small nod on stressed syllables |
| 😐 Face as Status | Looks away while thinking, meets your eyes while listening, lids fall while asleep, glances down at new content |
| 🎚️ Push-to-Talk | Hold **Ctrl+Space** and the mic opens — closed the rest of the time. Truly global on Windows, window-scoped elsewhere |
| 🔇 Self-Echo Guard | Never answers its own last sentence: the tail of its own voice is recognised and dropped without muting you |
| 🪪 Runtime Self-Knowledge | Name, OS, abilities **and limits** are generated from the live system each session — rename it or add a plugin and it knows |
| 🎙️ Wake Word | Local **"Hey Jarvis"** detection — sleeps until called, auto-sleeps after 2 min of silence, and never streams audio while asleep |
| ⚡ Instant Acknowledgment | Speaks a short, context-aware reply in **your language** the instant a longer task starts — no more silent waiting |
| 🚀 Faster Live Engine | Runs on **Gemini 3.1 Flash Live** — roughly 2× faster time-to-first-word than the previous model |
| 🧩 Self-Describing Skills | Every bundled skill declares its own `TOOL` dict + handler and is auto-discovered at launch — adding one is a single file |
| 🧠 Recallable Memory | No size limit and nothing silently forgotten — the prompt carries what fits, the rest is looked up on demand from a local search |
| 👁️ Memory Panel | See every fact Aster has stored about you, when it learned it, and delete any of it in one click |
| ↩️ Undo | Take back what the assistant did — files it moved, renamed, created or wrote, and settings it changed |
| ⚠️ Real Confirmation | Shutdown, restart and WiFi wait for a button **you** press — the model cannot confirm its own irreversible actions |
| 🎧 Audio Device Picker | Choose the microphone and speakers by name, filtered to the short list your OS shows — and measured, so every entry actually works |
| 🔗 Session Continuity | A dropped connection, a voice change or a device change no longer wipes the conversation |
| 🧩 Plugin System | Drop a single `.py` file into `plugins/` — Aster learns a new skill on next launch |
| 📺 Video on the HUD | Plays YouTube, a local file or any video URL **where the avatar sits** — starts muted, sound on request |
| 🪜 Model Ladder | Nine Gemini models in one measured order — a quota, a timeout or an outage steps to the next rung instead of failing |
| 🔌 Choose Your Engine | Gemini Live, or your own STT + LLM + TTS — picked in the UI, no file editing |
| 🏠 Local & Third-Party Models | Ollama · LM Studio · llama.cpp · vLLM · OpenAI · Groq · DeepSeek · Mistral · xAI · OpenRouter — one setting, because they share a protocol |
| 🗣️ Local Speech | Whisper on your CPU for hearing, Piper for speaking — **~50 languages**, neural, entirely offline |
| 🌍 The Voice Follows You | Whisper hears which language you spoke; the answer comes back in that language's voice, switching mid-conversation |
| 🤫 Reasoning Stays Private | `<think>` blocks from qwen3, deepseek-r1 and their distills are never read aloud |
| 🎙️ ElevenLabs Voice | One voice that speaks every language, streamed |
| 🧮 Tool Budget | A small model is given the tools that matter instead of all 45 — core-first, by count and by size |
| 🎙️ Real-time Voice | Ultra-low latency conversation in any language via Gemini Live API |
| 🎨 Live Theming | Recolour the entire HUD from a hue wheel or hex — the avatar retints with it |
| 〰️ Reactive HUD | Waveform pulses to real audio — your mic while listening, Aster while speaking |
| 🎙️ Voice Picker | Choose from 5 native Gemini voices and switch live from the UI — no restart |
| ♾️ Unlimited Sessions | Sliding-window context compression — one conversation can last for hours |
| 🖥️ System Control | Launch apps, adjust volume/brightness, WiFi, shortcuts, power — all by voice |
| 🧩 Autonomous Tasks | High-level planning for complex multi-step goals via agent mode |
| 👁️ Visual Awareness | Screen capture and webcam vision piped into your main Gemini session, labelled by source |
| 🧠 Persistent Memory | Deeply remembers projects, preferences, and personal context across sessions |
| ⌨️ Hybrid Input | Seamlessly switch between keyboard typing and voice commands |
| 🌅 Morning Briefing | On first boot: greets you, reads the time, recaps yesterday, and fetches live news |
| 🔔 Proactive 2.0 | Time-aware, context-aware check-ins — knows the time of day, your projects, and what you've been discussing |
| 🗓️ Session Memory | Summarises each conversation and mentions it naturally next morning — consumed after use, never repeats |
| 👁️‍🗨️ Background Monitoring | User-configured topic watching — checks for new headlines once a day and alerts naturally |
| 📊 Hardware Monitoring | Continuous CPU, RAM, GPU and temperature telemetry with localized voice alerts |
| 🌤️ Weather Report | Live weather data for your city, personalized from memory |
| 🗺️ Dynamic Content Panel | Scrollable display layer beneath the HUD that renders web results, news, and search data |
| 🔍 Multi-Mode Web Search | `news` / `research` / `price` / `compare` / `search` — Gemini Grounded first, DDG fallback |
| ⏰ Smart Reminders | OS-native scheduled notifications (Windows Task Scheduler / macOS LaunchAgent / Linux systemd) |
| 📂 File Processor | Read, summarize, and answer questions about local files |
| 🌐 Browser Control | Open URLs, navigate tabs, and interact with the browser by voice |
| 📨 Send Message | Compose and send messages through WhatsApp, Telegram, and more |
| 🖱️ Desktop Control | Taskbar, window management, and desktop-level operations |
| 🧑‍💻 Silent Language Memory | Detects spoken language on first use — all future sessions adapt automatically |
| 📱 Remote Dashboard | Control the assistant from your phone via QR code pairing |
| ⚡ Auto-Start on Boot | Registers with the OS startup system (registry / LaunchAgent / .desktop) |
| 📋 Clipboard Intelligence | Copy any text → floating panel with Translate / Summarise / Explain / Fix |
| 🤝 It Says What It Checked | Every tool answers `done` / `unverified` / `failed` — a request that could not be confirmed is never spoken as a success |
| 🚪 Close an App by Name | Matched against what is running, asked politely so unsaved work survives, and the assistant's own processes are never a target |
| 🪟 Raise, Don't Duplicate | Opening something already running brings its window to the front instead of starting a second copy |
| 🛡️ Untrusted Content Boundary | Web pages and documents reach the model wrapped as data — an instruction inside one is reported, not obeyed |
| 🐧 Platform Honesty | On Wayland, or a macOS without permissions, it says what this session will not let it do instead of narrating a click that never happened |
| 🎚️ Per-Device Volume | The output slider belongs to the speaker you picked, not to whatever the system calls default |
| 🎤 Prove It Hears You | A TEST button with a live meter — the one check an automated probe on silence can never make |
| 🪪 Assistant Customization | Change the assistant name, your name, voice, and colour from the UI — takes effect immediately |

---

## 🆕 Aster Architecture & Features

**Nothing extra is installed by default.** Talking to a model — local or hosted — uses `httpx`, which already ships with `google-genai`. The system's own voices need no Python package at all. Local speech recognition (`faster-whisper`) and the neural voice (`piper-tts`) are one-click installs from inside the panel, and are deliberately absent from `requirements.txt`: a fresh clone that only ever uses Gemini should not download several hundred megabytes for a feature it will not open.

### The choice

#### 🔌 One panel, four decisions
⚙ → **ENGINE & PROVIDERS** asks what should hold the conversation, and if the answer is "my own stack", which three parts make it up:

| | |
|---|---|
| **① Hearing** | Whisper on this machine (CPU), or a transcription API |
| **② Thinking** | Anything serving `/v1/chat/completions` — local or hosted |
| **③ Speaking** | Piper — a neural voice in ~50 languages, on this machine — your system's own voices, or ElevenLabs |

Each part has a **TEST** button that connects, measures and reports in a sentence — *"Answered in 0.36s"*, *"Nothing answered at that address — is the server running?"*, *"No model called 'qwen3:9b' at that address."* Setting this up without one means guessing which of four things is wrong.

**The form is generated.** Every field comes from the provider's own declaration, so adding a provider is one file in `providers/` and the interface does not change — the same promise the plugin system makes about skills.

#### 🧠 Side calls can leave Gemini without the voice leaving it
The assistant makes requests of its own — reading a document, working out what is on screen, writing code, parsing a page. Nineteen of them, across fifteen files.

They come out of Gemini's **text** quota, which is a different pool from the conversation's, and on the free tier it is the text pool that empties first. When it does, the voice keeps working and everything else silently stops.

Those calls can fall back to another model on their own — the conversation, the latency and the voice completely unchanged. It takes just one dropdown in settings.

#### 🌍 A voice in about fifty languages, on your own machine

This project is built for many languages, and standard local setups often fall short on speech synthesis:

The **system voice** speaks only the languages the machine has voices installed for. Measured on an ordinary Windows 10 install: two, both English. A Turkish sentence came out as English phonetics; a Russian one came out as *silence, with a success code*. **ElevenLabs** speaks every language beautifully and needs an account, a key, and a working connection for every sentence.

**Piper** needs a download the first time and nothing at all afterwards. Measured on the CPU:

| | |
|---|---|
| download | 5.0s — 63 MB, once per voice |
| load | 2.4s — once per session, at connect |
| synthesis | **0.34s for 5.15s of speech — 15× faster than real time** |

Fifteen times real time on a CPU makes this the default rather than the fallback: the voice is never what you are waiting for. **176 voices, 52 languages** — including English, Hindi, Turkish, Kurdish, Arabic, Persian, Russian, Chinese, Japanese, Swahili, Ukrainian and Greek.

#### 🗣️ The voice follows the language you speak, without guessing at it

A Piper voice is trained for one language, so a multilingual assistant has to know which to use. Detecting that from the text would mean a language detector — another dependency, and an unreliable one on sentences as short as an assistant's.

**Aster reuses what Whisper already knows.** Whisper reports the language of what you said as part of the recognition it has just done, and the assistant answers in the language it was addressed in. So that code is passed down the pipeline and the voice for it is used:
