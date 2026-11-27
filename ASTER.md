# Aster

Aster is a personal desktop voice assistant adapted from Mark LVI by FatihMakes. The source license and upstream documentation are included. This adaptation is for noncommercial use. [Upstream project](https://github.com/FatihMakes/Mark-LVI) · [License](LICENSE)

## Start on Windows

Open `Launch Aster.cmd`. Choose **Open workspace** to explore before connecting a model. Type `/help` for local commands, `/status` for this computer's metrics, or `/activity` for recent assistant actions. The activity panel keeps up to 100 entries for the current process and records action names, timestamps and outcomes.

For voice and model chat, choose one of these setups:

- **Gemini Live:** Open **Settings → Gemini setup**, enter your Gemini API key, and initialize. If you previously selected your own stack, switch back to Gemini Live in **Engine & Providers**.
- **Your own stack:** Open **Settings → Engine & Providers**, select your own stack, and choose an LLM. Enter its endpoint and model, then test and save. For voice, select a speech recognition provider and a voice provider too. This path works without a Gemini key, though some background actions may need a configured background model or their own service credentials.

For a new installation, use Python 3.11 or newer. On Windows:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe setup.py
```

`setup.py` installs Python dependencies and browser engines. The optional wake word still listens for “Hey Jarvis.” Enable it in Settings if you want it.

## How the reference works

| Layer | Source | Role |
| --- | --- | --- |
| Desktop | `ui.py`, `core/avatar.py`, `core/viseme.py` | PyQt HUD, rendered avatar, audio state, lip sync, chat, settings and control panels |
| Session | `main.py`, `core/echo.py`, `core/wake_word.py` | Audio capture and playback, push to talk, wake word, session resume and action dispatch |
| Models | `core/gemini.py`, `core/llm_client.py`, `providers/` | Gemini Live and an interchangeable speech recognition, model and voice pipeline. Both engines feed the same action dispatcher |
| Tasks | `actions/`, `core/action_loader.py`, `core/plugin_loader.py` | Discovers actions and plugins from declarations. Bundled actions cover desktop controls, browser, vision, files, media, reminders, search and monitoring |
| State | `memory/`, `core/confirm.py`, `core/undo.py`, `core/outcome.py` | Local configuration and searchable memory, confirmation and undo, and structured action results |
| Phone | `dashboard/` | FastAPI dashboard with QR pairing and command relay |

The attached folder included complete source, so the REA skill routed the review to source inspection. Local smoke checks exercise onboarding, the action dispatcher and the UI. The bundled provider suite covers the shared session interface, provider configuration, tool calls, and speech behavior with test doubles. Live Gemini, local model inference, physical audio devices and phone pairing require separate checks with the corresponding services or hardware.

## Changes from Mark LVI

- Aster identity and a violet HUD theme with the existing theme controls.
- Workspace access before model setup and a provider setup path that accepts a local model without a Gemini key.
- Recent actions for either conversation engine. The panel distinguishes verified, unverified, failed and pending outcomes where an action provides that status.
- Background provider selection avoids repeated disk checks during bursts and refreshes as soon as settings are saved from the desktop.
- The concurrent wake word import fix from the adjacent working copy.
- Correct ignore patterns for credentials and runtime data. This copy starts with fresh configuration and memory.
