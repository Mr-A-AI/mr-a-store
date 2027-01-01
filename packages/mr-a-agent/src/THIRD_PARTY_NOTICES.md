# Third-party notices

Mr.A Agent core is Python standard library only. Optional/external
components keep their own licences and are not bundled as binaries:

- llama.cpp / llama-server — MIT. GGUF model files keep their model
  licences (e.g. Qwen Apache-2.0, Gemma Terms, Llama Community).
- LiteRT-LM / .litertlm models — Google AI Edge / Gemma Terms.
- Telegram TinyASR — Apache-2.0 (model pack + library).
- edge-tts — GPL-3.0 (optional pip package, user-installed).
- Ollama, LM Studio — their own licences; user-installed servers.
- Cloud brain providers (OpenAI, Groq, Gemini, OpenRouter, ...)
  — user supplies their own API key and accepts provider terms.

Model downloads come from upstream (Hugging Face) via the Store
catalog; check each package manifest licence before commercial use.
