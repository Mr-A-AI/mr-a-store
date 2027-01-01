# Mr.A Store

Mr.A Agent နဲ့ Mr.A app တွေအတွက် public package store ပါ။
A public package store for Mr.A Agent and Mr.A apps — agents/apps download
packages, models and coding tools from here.

## Catalog

```
https://raw.githubusercontent.com/Mr-A-AI/mr-a-store/main/catalog.json
```

## ဘယ်လိုအလုပ်လုပ်လဲ / How it works

1. App/agent က `catalog.json` ကို ဖတ်တယ်
2. ရွေးတဲ့ package ရဲ့ `packages/<id>/manifest.json` ကို ဖတ်တယ်
3. Manifest ထဲက `download_url` ကနေ download လုပ်တယ်
   (ဒါမှမဟုတ် `install.command` ကို user ခွင့်ပြုချက်နဲ့ run တယ်)
4. `sha256` ရှိရင် စစ်တယ် — မကိုက်ရင် install မလုပ်ဘူး
5. ပြီးမှ install / extract / run လုပ်တယ်

## Packages

| id | အမျိုးအစား | ဖော်ပြချက် |
|---|---|---|
| `mr-a-agent` | agent | Mr.A Agent terminal source v0.11.1 (`packages/mr-a-agent/src/`) |
| `tinyasr` | speech-to-text | Offline မြန်မာအသံစာပြောင်း pack (Apache-2.0, မူရင်း URL) |
| `edge-tts` | text-to-speech | မြန်မာအသံ Nilar / Thiha (`pip install edge-tts`) |
| `llama-cpp` | local-model-runtime | Local GGUF brain (`pkg install llama-cpp`) |
| `termux-tools` | coding-tools | git / python / termux-api / android-tools |

## Local model များ (GGUF)

Model file တွေက 0.8–2GB ရှိလို့ git repo (ဖိုင်တစ်ခု 100MB limit) ထဲ တင်လို့ မရပါ။
Store catalog က manifest နဲ့ download လမ်းညွှန်ပဲ ပေးပြီး၊ file အစစ်ကို မူရင်း
Hugging Face ကနေ တိုက်ရိုက် download လုပ်ရပါတယ် (size + licence ကြောင့်ပါ)။
Download ပြီးရင် `~/agent-terminal/models/` ထဲ ထည့်ပြီး Mr.A Agent
Settings > Local model မှာ ရွေးပါ။ `llama-cpp` package အရင် တပ်ထားရမယ်။

| အစဉ် | model | size | RAM | ဘယ်သူ့အတွက် |
|---|---|---|---|---|
| 1 | `gemma-3-1b-it-gguf` | ~0.81GB | ~1.7GB | အပေါ့ဆုံး၊ အမြန်ဆုံး — အရင်စမ်းဖို့ |
| 2 ⭐ | `qwen2.5-1.5b-instruct-gguf` | ~1.12GB | ~2GB | **အကြံပြုချက်** — မြန်မာစာ + coding balanced |
| 3 | `qwen2.5-coder-1.5b-gguf` | ~1.12GB | ~2GB | Coding သီးသန့် |
| 4 | `llama-3.2-3b-instruct-gguf` | 2.02GB | ~3.5GB | ပိုတော်၊ ဒါပေမဲ့ ဖုန်းမှာ လေးတယ် |

Infinix အတွက် အကြံပြုချက်: အရင် Gemma 1B နဲ့ စမ်း၊ အဆင်ပြေရင်
Qwen2.5 1.5B ကို အဓိက local brain အဖြစ် သုံးပါ။ Llama 3B က နောက်ဆုံးမှ။

## Mr.A Agent တပ်နည်း (Termux)

```bash
mkdir -p ~/agent-terminal && cd ~/agent-terminal && curl -L -o agent.py https://raw.githubusercontent.com/Mr-A-AI/mr-a-store/main/packages/mr-a-agent/src/agent.py && python agent.py
```

Browser မှာ `http://127.0.0.1:8765` ဖွင့်ပါ။

## Package အသစ် ထည့်နည်း

1. `packages/<id>/manifest.json` ဖန်တီးပါ (`schema/package.schema.json` ကြည့်ပါ)
2. `catalog.json` ထဲ entry ထည့်ပါ
3. `python3 scripts/list-packages.py` နဲ့ စစ်ပါ

## စည်းမျဉ်း / Rules

- Licence မရှင်းတဲ့ package မထည့်ရ၊ source URL + licence အမြဲ ဖော်ပြရမယ်
- **API key / token / secret လုံးဝ မထည့်ရ** — key တွေ device ပေါ်မှာပဲ ရှိရမယ်
- Model/binary ကြီးတွေ repo ထဲ မတင်ရ၊ မူရင်း URL ညွှန်းပါ
- Local file ပါရင် `sha256` ထည့်ပါ
