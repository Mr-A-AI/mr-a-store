# Privacy — local-first

- Chats, memory, goals, jobs, models and API keys are stored on
  your device (see INSTALL.md for folders). Nothing is uploaded
  by Mr.A Agent itself.
- Cloud brains: your prompt (and tool output) is sent to the
  provider you configured, under that provider's terms. Local
  models (GGUF/LiteRT-LM/Ollama/LM Studio) keep prompts on-device.
- Voice: Edge/Google TTS sends the text to synthesize online;
  TinyASR speech-to-text runs offline on-device.
- Web search/fetch tools contact the sites you ask about.
- Backups exclude API keys. Logs are local and secret-redacted.
- LAN hosting exposes the UI to your network behind an access
  code. Never expose it to the public internet.
