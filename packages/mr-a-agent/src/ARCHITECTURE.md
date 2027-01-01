# Mr.A Agent — Architecture (portable foundation, v0.13.0)

User prompt > Brain > Terminal > Output > Brain > User.
The agent is the translator between an ordinary user and the terminal.
The brain is swappable; the terminal loop never changes with the brain.

## Layers

1. **Platform layer** (top of `agent.py`) — the only place that knows
   about operating systems:
   - `detect_platform()` — Windows / macOS / Linux / Android /
     Android-Termux / other, plus arch. Pure and mockable.
   - `platform_dirs()` — OS-standard data/config/cache folders
     (Windows `%APPDATA%`, macOS `~/Library/Application Support`,
     Linux XDG, Android/Termux `~/.mr-a-agent`).
   - `shell_info()` / `command_argv()` / `shell_guidance()` —
     PowerShell/cmd on Windows, bash/zsh/sh elsewhere; the brain is
     told which shell syntax to use.
   - `install_hint()` / `package_manager()` — pkg / winget / brew /
     apt-dnf-pacman guidance. Guidance only; installs need approval.
   - `suggested_model_dirs()` — generic model folders
     (Downloads/Documents/Models). No phone-brand or app-specific
     path is baked in; users add folders in Settings
     (`model_scan_dirs`) or `MR_A_MODEL_DIRS`.
2. **Engine adapters** — `engine_status()` reports every brain
   backend the same way (detect / ready / install guidance / health):
   Cloud OpenAI-compatible, Ollama, LM Studio, llama.cpp GGUF,
   LiteRT-LM `.litertlm`. A missing engine is graceful guidance,
   never a crash or a fake success.
3. **Agent core** — loop, approval modes (Interactive/Plan/
   Autopilot), tool permissions, task journal + resume, quota
   queue + key pools, cache, memory/identity/goals/jobs, skills,
   MCP client, structured tools. Platform-neutral.
4. **UI** — embedded compact web UI (Burmese/English switch),
   Model Manager (Installed/Store/Import), Setup Wizard, health.
5. **Store** — `mr-a-store` catalog JSON: agent source, TinyASR,
   voice, coding tools, local models. Update check compares the
   catalog version; downloads verify size/SHA-256 when provided.

## Data folders & compatibility

- Existing installs with `config.json`/`history.json` beside
  `agent.py` stay in **portable mode**: data remains beside the
  program, updates by zip extraction preserve everything.
- Fresh installs use OS-standard folders (above). The program
  folder can be read-only.
- Overrides: `MR_A_HOME`, `MR_A_DATA_DIR`, `MR_A_CONFIG_DIR`,
  `MR_A_CACHE_DIR`, `MR_A_WORKSPACE`, `MR_A_MODELS_DIR`,
  `MR_A_SKILLS_DIR`, `MR_A_MODEL_DIRS`, `MR_A_SHELL`, `MR_A_LANG`,
  `MR_A_PORTABLE=1`.
- Config has `schema_version` with migrations (`migrate_config`);
  user values are always preserved.

## Security defaults

- Binds `127.0.0.1` by default. LAN hosting requires an access
  code (auto-generated if omitted). Never expose publicly.
- API keys stay local; browser sees counts only; terminal reads of
  secret files are blocked; backups/cache/git/store exclude keys.
- Optional PIN encryption for key pools; app lock.
- Destructive/root commands always need approval; secret access is
  always blocked. Structured `app.log` (JSON lines, redacted) +
  `errors.log` with error codes.

## Product notes

- Core: Python 3.10+ standard library only, one file (`agent.py`).
  Optional deps (edge-tts, litert-lm, llama.cpp) are isolated
  behind adapters/detection.
- i18n string table (`STRINGS`, my/en) + Settings language switch.
- Accessibility: aria labels, focus-visible outlines,
  prefers-reduced-motion, `lang` attribute follows the setting.
- Licence: see `LICENSE` (placeholder — owner to choose before
  public sale) and `THIRD_PARTY_NOTICES.md`. Privacy: `PRIVACY.md`.
