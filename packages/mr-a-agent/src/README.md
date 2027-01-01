# Mr.A Agent v0.16.0 (agent-terminal)

User prompt > Mr.A Agent brain > Terminal > Output > Brain > User

## Run

```bash
python agent.py
```

Browser မှာ ဖွင့်ပါ: http://127.0.0.1:8765

- Computer: Python ရှိရင် ရပြီ။ ဘာမှ ထပ် install လုပ်စရာ မလိုပါ။
- ဖုန်း: Termux ထဲမှာ `python agent.py` run ပြီး ဖုန်း browser နဲ့ ဖွင့်ပါ။
  Termux မှာ Python မရှိသေးရင် အရင် `pkg install python` လုပ်ပါ။
- တခြား device က သုံးချင်ရင်: `python agent.py --host 0.0.0.0 --code ကိုယ်ကြိုက်တဲ့ကုဒ်`
  ပြီးရင် တခြား device browser မှာ `http://<ဒီစက်-IP>:8765` ဖွင့်ပြီး code ထည့်ပါ။
  Wi-Fi တစ်ခုတည်း ဖြစ်ရပါမယ်။ Public internet ပေါ် မတင်ပါနဲ့။

## Brain

ပထမဆုံး ဖွင့်ရင် Brain settings ပေါ်လာမယ်။

- Cloud: platform ရွေး၊ model ID နဲ့ API key ထည့်ပါ။ "Model list ယူမယ်" ခလုတ်နဲ့
  model စာရင်း ယူပြီး နှိပ်ရွေးနိုင်ပါတယ် (အရင် သိမ်းထားဖို့ လိုပါတယ်)။
- API keys: တစ်ကြောင်းတစ်ခု အများကြီး ထည့်နိုင်ပါတယ်။ Limit (429/413)
  ထိရင် နောက် key ကို အလိုအလျောက် ပြောင်းသုံးပါမယ်။ Organization
  တစ်ခုတည်းက key တွေက limit မျှသုံးတာမို့ provider/org မတူတဲ့ key က
  ပိုအသုံးဝင်ပါတယ်။ အလွတ်ထားပြီး သိမ်းရင် key အဟောင်း မပျောက်ပါ။
- ဒုတိယ Brain (fallback): ပထမ Brain key အားလုံး limit/error ဖြစ်ရင်
  အလိုအလျောက် ပြောင်းသုံးပါမယ်။ Fallback မှာလည်း key အများကြီး ရပါတယ်။
- Local: Ollama / LM Studio local server ချိတ်နိုင်ပါတယ်။ ဒါမှမဟုတ် Settings ထဲက
  Local model မှာ `.gguf` model download/import လုပ်ပြီး Run နှိပ်ပါ
  (Termux ဆိုရင် အရင် `pkg install llama-cpp`)။
- API key တွေကို ဒီ folder ထဲက `config.json` မှာပဲ သိမ်းပါတယ်။
  အဲဒီ file ကို ဘယ်သူ့ကိုမှ မပို့ပါနဲ့။

## v0.9.0 အသစ်တွေ (အားလုံး တစ်ပြိုင်တည်း)

- **ဖုန်းပေါ်မှာ အမြဲရှိ**: Settings > "ဖုန်းပေါ်မှာ အမြဲရှိ" မှာ Termux:Boot
  auto-start တပ်နိုင်တယ် (boot script က `termux-wake-lock` + watchdog နဲ့
  run ပြီး server ပျက်ရင် အလိုအလျောက် ပြန်ဖွင့်တယ်)။ Wake-lock ဖွင့်/ပိတ်
  ခလုတ် ပါတယ် (Termux:API app + `pkg install termux-api` လိုတယ်)။
  `python agent.py --watchdog` ကိုလည်း တိုက်ရိုက် သုံးနိုင်တယ်။
  Browser menu က "Add to Home screen" နဲ့ PWA အဖြစ် ထည့်နိုင်တယ်။
- **Streaming**: အဖြေ စာလုံးတွေ တဖြည်းဖြည်း ပေါ်လာတယ်။ Terminal/tool
  အဆင့်တွေလည်း live ပြတယ်။ Stream မရရင် အလိုအလျောက် ပုံမှန် ပြန်သုံးတယ်။
- **Vision**: ＋ menu > ပုံပို့ နဲ့ ပုံ (jpeg/png/webp, 4MB အထိ) ပို့ပြီး
  မေးနိုင်တယ်။ Vision ရတဲ့ model လိုပါတယ်။ ပုံကို workspace/uploads မှာ
  သိမ်းပြီး history ထဲ base64 မထည့်ပါ။
- **Web search**: Agent က `web_search` tool နဲ့ ရှာပြီး source တွေကို
  `web_fetch` နဲ့ ဖတ်၊ URL ကိုးကား ဖြေနိုင်တယ် (key မလိုပါ၊ site က
  ပိတ်ရင် မရနိုင်ပါ)။
- **Token/cost မီတာ**: Settings နဲ့ chat အောက်မှာ token စုစုပေါင်း ပြတယ်။
  Model ဈေး (USD / token ၁ သန်း) ထည့်ရင် cost ခန့်မှန်း ပြတယ်။
- **Light Brain + Routing**: လွယ်တဲ့ မေးခွန်းကို model သေးနဲ့ ဖြေပြီး
  token ချွေတာနိုင်တယ် (Auto/Manual/ပိတ်)။ Chat အောက်မှာ Brain ရွေးတဲ့
  chip လည်း ပါတယ်။
- **🔒 PIN encryption**: Settings မှာ PIN ထားရင် API key အားလုံးကို
  encrypt လုပ်ပြီး သိမ်းတယ် (config.json ထဲ plain text မရှိတော့ပါ)။
  App lock ဖွင့်ရင် UI ဖွင့်တိုင်း PIN လိုတယ်။ PIN မေ့ရင် Termux မှာ
  `python agent.py --reset-pin` run ပါ — encrypt ထားတဲ့ key တွေ
  ပျောက်ပြီး အသစ် ပြန်ထည့်ရမယ်၊ chat/memory ကျန်ပါတယ်။
- **MCP**: Settings မှာ MCP server (stdio) ထည့်နိုင်တယ်။ Agent က
  `mcp_list` / `mcp_call` tool သုံးပြီး၊ call တိုင်း ခွင့်ပြုချက် တောင်းတယ်။
- **Skill ကိုယ်တိုင်ဆောက်**: Agent က `skill_create` နဲ့ skill အသစ်
  ရေးနိုင်တယ် (ခွင့်ပြုချက်နဲ့)။
- **File editor + diff**: Library မှာ ဖိုင်ကို ပြင်ပြီး diff ကြည့်ပြီး
  သိမ်းနိုင်တယ်။ Agent ရဲ့ `file_edit` လည်း diff နဲ့ ခွင့်ပြုချက် တောင်းတယ်။
- **Git**: Library မှာ git status/diff/commit/init ရတယ်။ Agent tool
  `git_status` / `git_commit` လည်း ပါတယ် (commit က ခွင့်ပြုချက် လို)။
- **အသံ**: အဖြေအောက်မှာ 🔊 ဖတ်ပြတဲ့ ခလုတ်၊ auto-read toggle၊
  အသံနဲ့ ပြောတာ မြန်မာ/English ရွေးနိုင်ပြီး ပြောနေတုန်း စာ ပေါ်လာတယ်။

## v0.8.2 အသစ်တွေ (Muse app နဲ့ ပိုတူအောင်)

- အောက် tab bar: Chat / Feed / Ideas / Goals / နောက်ခံ (icon + active dot)။
  Feed = အကျဉ်းချုပ်/health/activity/error card တွေ၊ Ideas = suggestion
  card တွေ + Skills toggle၊ Goals = goal + အချိန်ဇယား job၊
  နောက်ခံ = background task ထည့်/ခွင့်ပြု/ရပ်။
- Drawer က Muse ပုံစံ: Agent နာမည်ကြီး၊ TABS / MORE (Library =
  workspace ဖိုင်များ၊ Skills၊ Settings၊ ကိုယ့်စနစ်) / SIDE CHATS၊
  အောက်မှာ gear + Search pill + chat အသစ် ခလုတ်။
- Header: floating စက်ဝိုင်းခလုတ်တွေ၊ အလယ်မှာ blob avatar character +
  နာမည် pill (model ပါ)၊ ••• menu (theme/settings/အကျဉ်းချုပ်/backup)။
- Composer: စာမရေးခင် mic ပဲ ပေါ်ပြီး စာရေးမှ send ခလုတ် ပေါ်တယ်။
- Feature/endpoint အားလုံး အရင်အတိုင်း။ Update ပြီးရင် browser ကို
  hard-refresh လုပ်ပါ။

## v0.8.1 အသစ်တွေ (Muse ပုံစံ UI/UX)

- UI/UX ကို Muse app ပုံစံ ပြန်ပြင်ထားပါတယ်: သန့်ရှင်းတဲ့ neutral အရောင်၊
  assistant စာက bubble မပါဘဲ avatar နဲ့၊ user စာက ညာဘက် bubble၊
  markdown render (bold/list/code block + copy/table/link၊ XSS escape ပါ)၊
  စာ copy/ပြန်မေး ခလုတ်၊ suggestion card grid၊ floating composer +
  ＋ menu (Brain/ဖိုင်တင်/မှတ်ဉာဏ်/အချိန်ဇယား)၊ approval option card၊
  drawer မှာ profile + chat ရှာတာ၊ settings ကို group card တွေနဲ့၊
  toast အသိပေးချက်။ Light/dark နှစ်မျိုးစလုံး ရပါတယ်။
- Feature/endpoint အားလုံး အရင်အတိုင်း ကျန်ပါတယ်။ Update ပြီးရင်
  browser ကို hard-refresh လုပ်ပါ။

## v0.8.0 အသစ်တွေ (Mr.C/Muse ပုံစံ)

- **Identity ဖိုင်များ**: `SOUL.md` (agent စရိုက်), `USER.md` (user အကြောင်း),
  `MEMORY.md` (ရေရှည် မှတ်ဉာဏ်) — ပထမဆုံး run မှာ နမူနာ ဆောက်ပေးပြီး
  ရှိပြီးသား မဖုံးပါ။ Settings > Identity ဖိုင်များ မှာ ပြင်/သိမ်းနိုင်တယ်။
  `memory.md` အဟောင်းလည်း ဆက်အလုပ်လုပ်တယ်။
- **မှတ်ဉာဏ် ပြန်ခေါ်တာ**: မေးခွန်းနဲ့ ဆိုင်တဲ့ အဟောင်း chat/memory ကို
  အလိုအလျောက် ရှာပြီး brain ကို ထည့်ပေးတယ်။
- **Tools**: Brain က terminal အပြင် `memory_search`, `web_fetch`
  (public page ကို စာသားအဖြစ် ဖတ်၊ local/private address ပိတ်),
  `save_memory` (ခွင့်ပြုချက်နဲ့မှ MEMORY.md မှာ မှတ်), `goal_add`,
  `goal_done` (ခွင့်ပြုချက်လို) သုံးနိုင်တယ်။
- **နောက်ခံအလုပ်**: Drawer မှာ အလုပ် ထည့်ထားပြီး main chat ဆက်သုံးနိုင်တယ်
  (တစ်ပြိုင်တည်း ၂ ခုအထိ)။ ခွင့်ပြုချက်လိုရင် ရပ်စောင့်ပြီး Drawer မှာ
  ခွင့်ပြု/ငြင်း/ရပ် လုပ်နိုင်တယ်။
- **အချိန်ဇယား**: Settings မှာ job ထည့်နိုင်တယ် — တစ်ခါပဲ/နေ့တိုင်း၊
  prompt လွတ်ရင် သတိပေးချက်၊ prompt ပါရင် နောက်ခံအလုပ် run မယ်။
  Server restart လုပ်လည်း `jobs.json` မှာ ကျန်တယ်။ ၁ ရက်ကျော် လွတ်သွားတဲ့
  once job ကို မနှိုးဘဲ "လွတ်သွားပြီ" လို့ မှတ်တယ်။
- **Goals**: Drawer မှာ goal ထည့်/ပြီး/ဖျက် ရတယ်။ လုပ်နေဆဲ goal တွေကို
  brain က သိထားတယ်။
- **Chat ချုံ့တာ**: Chat ရှည်လာရင် (၃၀ ကျော်) အဟောင်းကို အကျဉ်းချုပ်ပြီး
  brain ကို ပို့တယ်။ မူရင်း history မပျောက်ပါ။
- **နေ့စဉ် အကျဉ်းချုပ်**: Chip/Settings ကနေ အခုပဲ ကြည့်နိုင်တယ်၊
  အချိန်သတ်မှတ်ထားရင် နေ့တိုင်း အဲဒီအချိန်မှာ ပြမယ်။
- **Activity မှတ်တမ်း**: Task/job/goal/tool လုပ်တာတွေ `activity.log`
  မှာ မှတ်တယ် (secret မပါ)။ Settings မှာ ကြည့်နိုင်တယ်။

## v0.7.2 အသစ်တွေ (ကိုယ့်စနစ် ကိုယ်ပြင်)

- **အခြေအနေ စစ်တာ**: Settings > ကိုယ့်စနစ် > အခြေအနေ စစ်မယ်၊ ဒါမှမဟုတ်
  `python agent.py --health` — version, Brain, config/history, folder များ,
  skills, disk, error အရေအတွက်, llama-server, port ကို ✓/⚠/✕ နဲ့ ပြပါတယ်။
  API key လုံးဝ မပြပါ။
- **ကိုယ်တိုင် ပြင်ဆင်တာ**: Settings > ကိုယ့်စနစ် > ပြင်ဆင်မယ်၊ ဒါမှမဟုတ်
  `python agent.py --repair` — folder ပျောက်ရင် ဆောက်၊ skill မရှိရင် နမူနာ
  ပြန်ထည့် (ရှိပြီးသား မဖုံး), config/history ပျက်ရင် `.broken-<အချိန်>`
  အဖြစ် သိမ်းထားပြီး အသစ်လုပ် (ဖိုင်အဟောင်း မဖျက်၊ config ပျက်ရင် key
  အသစ် ပြန်ထည့်ရပါမယ်), `errors.log` ကြီးရင် ချုံ့၊ permission ပြင်ပါတယ်။
  Server စဖွင့်တိုင်း လုံခြုံတာတွေ အလိုအလျောက် စစ်/ပြင်ပြီး တစ်ကြောင်း ပြပါတယ်။
- **Error မှတ်တမ်း**: `errors.log` မှာ Brain error (status ပဲ), command
  ပျက်တာ, server error တွေ အချိန်နဲ့ မှတ်ပါတယ်။ Key/org ID မပါပါ။
  Settings > ကိုယ့်စနစ် > Error များ မှာ နောက်ဆုံး ၂၀ ကြောင်း ကြည့်နိုင်ပါတယ်။
- **ကိုယ့်ကိုယ်ကို မြှင့်တာ**: Chat မှာ "ကိုယ့်စနစ်ကို စစ်ပြီး လိုတာ ပြင်ပေးပါ"
  chip ပါပါတယ်။ Agent က health/error အရင်ဖတ်၊ code ပြင်မယ်ဆို အစီအစဉ်
  အရင်ပြောပြီး ခွင့်ပြုချက်တောင်း၊ `agent.py.bak` backup လုပ်၊ ပြင်ပြီး
  `python agent.py --selftest` (compile + temp server စမ်း) run ပါတယ်။
  FAIL ဆိုရင် backup ကို ချက်ချင်း ပြန်တင်ပြီး၊ PASS ဆိုရင် server restart
  လုပ်ခိုင်းပါမယ်။

## v0.7.1 အသစ်တွေ

- **Key pool**: primary/fallback နှစ်ခုစလုံးမှာ key အများကြီး (တစ်ကြောင်းတစ်ခု)၊
  429/413/401 ထိရင် key လှည့်သုံးပြီး 60 စက္ကန့် အနားပေးပါတယ်။
- **413 ကာကွယ်**: request ကြီးလွန်းရင် context ချုံ့ပြီး ပြန်စမ်းပါတယ်။
  Error စာမှာ org ID / raw JSON မပြတော့ပါ။
- **ထပ်ခါထပ်ခါ command ကာကွယ်**: command တစ်ခုတည်း ၂ ကြိမ်ထက် ပို
  run မပေးတော့ပါ။
- **ဖိုင်ကြီး cat ကာကွယ်**: 20KB ထက်ကြီးတဲ့ဖိုင်ကို `cat` လုပ်ရင် အရွယ်အစားနဲ့
  ပထမ ၄၀ ကြောင်းပဲ ပြပြီး `grep -n` / `sed -n` သုံးခိုင်းပါတယ်။
- Context ချုံ့ထားလို့ token ကုန်တာ သက်သာပါတယ်။

## v0.7.0 အသစ်တွေ

- **Stop + အခြေအနေ**: အလုပ်လုပ်နေတုန်း ■ ခလုတ်နဲ့ ရပ်နိုင်တယ်၊
  Brain စဉ်းစားနေ / Terminal run နေတာ chat မှာ ပြပါတယ်။
- **Skills**: `skills/` folder ထဲက `.md` ဖိုင်တိုင်းက skill တစ်ခုပါ။
  Drawer ထဲမှာ ဖွင့်/ပိတ် လုပ်နိုင်တယ်။ နမူနာ: `termux.md`, `web.md`။
  Skill အသစ် ထည့်ချင်ရင် `.md` ဖိုင် ထည့်လိုက်ရုံပဲ (ပထမဆုံး `#` စာကြောင်းက နာမည်)။
- **မှတ်ဉာဏ်**: Settings ထဲမှာ `memory.md` ကို ပြင်/သိမ်းနိုင်တယ်။
  Agent က အဲဒါကို မှတ်ထားပြီး ဖြေပါမယ်။
- **ဖိုင်များ**: Drawer ထဲမှာ workspace ဖိုင် preview (စာ/ပုံ)၊ download၊
  ဖိုင်တင် (20MB အထိ) ရပါတယ်။
- **Backup**: Settings ထဲက Backup zip မှာ history/memory/skills ပါပြီး
  API key လုံးဝ မပါပါ။

## လုံခြုံရေး

- Host က ပုံမှန်အားဖြင့် ကိုယ့်စက်ထဲမှာပဲ ပွင့်ပါတယ် (`127.0.0.1`)။
  LAN host လုပ်ရင် access code အမြဲ လိုပါတယ်။
- ပြုပြင်တဲ့ command တိုင်းကို မလုပ်ခင် အရင်မေးပါတယ်
  (အလုပ်တစ်ခုကို တစ်ခါပဲ မေးတာ default)။ အန္တရာယ်ရှိတာတော့ အမြဲ မေးပါတယ်။
- `config.json`, API key, SSH key တွေကို agent ဖတ်လို့ မရအောင် ပိတ်ထားပါတယ်။
- Agent အလုပ်လုပ်တဲ့နေရာက `workspace/` folder ပါ။
- Update လုပ်ရင် zip က `agent.py` ကိုပဲ ဖုံးပါတယ်။ `config.json` /
  `history.json` / `memory.md` / `models/` က zip ထဲ မပါလို့ မပျောက်ပါ။


## v0.9.1 အသစ်တွေ (Mr.A Agent brand + quota/cache/security)

- Brand name ကို **Mr.A Agent** အဖြစ် သတ်မှတ်ထားပါတယ် (UI/PWA/README)။
  Folder/zip နာမည်က update လွယ်အောင် agent-terminal အတိုင်း ထားပါတယ်။
- **Rate-limit queue**: တစ်မိနစ် အတွင်း cloud Brain ခေါ်တာ အများဆုံး
  `max_calls_per_min` (default 20၊ Settings သို့မဟုတ် `--max-calls N`)။
  ပိုရင် queue မှာ စောင့်ပြီး အလှည့်ကျ ဆက်လုပ်မယ်၊ Stop နှိပ်ရင် ရပ်မယ်။
  Local llama-server က quota မသုံးပါ။
- **Cache**: မေးခွန်းတူရင် `cache.json` က အဖြေဟောင်း ပြန်ပေးပြီး API
  မခေါ်ပါ။ သက်တမ်း default 3600s (`--cache-age SECONDS`၊ 0 = ပိတ်)။
  ပုံပါတဲ့ မေးခွန်းကို cache မလုပ်ပါ။ Settings မှာ ရှင်းလို့ရပါတယ်။
- **Key လုံခြုံရေး**: PIN မထားဘဲ key တွေ plain text ရှိနေရင် Health နဲ့
  Settings မှာ သတိပေးမယ်။ PIN မရှိဘဲ အလိုအလျောက် encrypt မလုပ်ပါ
  (key ပြန်မရနိုင်လို့)။ PIN ထားရင် disk မှာ plaintext မကျန်ပါ။
- **Local fallback**: `--use-local` ဆို local .gguf ကိုပဲ သုံးမယ်။
  Settings မှာ auto local fallback ဖွင့်ထားရင် cloud quota ပြည့်တဲ့အခါ
  local model ကို အလိုအလျောက် ပြောင်းသုံးမယ်။
- CLI: `--help`, `--version`, `--max-calls`, `--cache-age`, `--use-local`။
- `requirements.txt`: Python standard library ပဲ သုံးပါတယ်၊ pip package
  ထပ် install လုပ်စရာ မလိုပါ။


## v0.9.2 အသစ်တွေ (မြန်မာအသံ TTS)

- ဖုန်း browser မှာ မြန်မာအသံ မရှိရင်တောင် server ကနေ မြန်မာအသံ
  ထုတ်ပေးမယ်။ 🔊 ဖတ်ပြမယ် ခလုတ်နဲ့ auto-read က ဒါကို သုံးတယ်။
- Engine: Auto (Edge အရင်၊ မရရင် Google) / Edge / Google / Browser။
  Settings > မြန်မာအသံ မှာ ရွေးနိုင်တယ်။
- Edge အသံ: Nilar (အမျိုးသမီး) / Thiha (အမျိုးသား)၊ မြန်နှုန်း ညှိနိုင်တယ်။
  အရင် Termux မှာ `pip install edge-tts` တပ်ထားရပါမယ်။
- Edge မရှိရင် Google Translate TTS ကို အလိုအလျောက် သုံးမယ်။
  နှစ်ခုစလုံး internet လိုပါတယ်။
- အသံ cache: `workspace/tts-cache/` မှာ သိမ်းပြီး စာတူရင် ထပ်မထုတ်ပါ
  (50MB အထိ၊ အဟောင်းတွေ အလိုအလျောက် ရှင်းတယ်)။
- Settings မှာ "အသံစမ်းမယ်" ခလုတ်နဲ့ စမ်းနိုင်တယ်။


## v0.10.0 အသစ်တွေ (ကိုယ်ပိုင် UI + task resume + TinyASR)

- **ကိုယ်ပိုင် design identity**: deep teal + amber၊ compact density၊
  animated robot avatar (idle/thinking/working/speaking/error/offline)၊
  glass top/bottom bar တွေ scroll ဆွဲရင် auto-hide (အပေါ်အစွန်းနှိပ်ရင်
  ပြန်ပေါ်)၊ chat မြင်ကွင်း အကျယ်ဆုံး။
- **Settings အမျိုးအစားများ**: Brain & Keys / အသံ / မှတ်ဉာဏ် /
  Automation / System / လုံခြုံရေး / အသွင်အပြင် / About — တစ်ခုချင်း
  ဖွင့်ကြည့်ရပြီး search ရှာလို့ရတယ်။ ရှည်လျား scroll မရှိတော့ပါ။
- **Live status**: status pill (လုပ်နေတယ်/စဉ်းစားနေတယ်/Terminal
  run/ခွင့်ပြုချက်စောင့်/ပြီးပြီ/ပြတ်သွား + အချိန်)၊ thinking timeline၊
  terminal live preview panel၊ heartbeat + ပြတ်ရင် banner၊
  browser notification (ဖွင့်ထားရင်)။
- **Task journal + resume**: အလုပ်တိုင်း `tasks.json` မှာ မှတ်ထားတယ်။
  Browser refresh/ပိတ်လိုက်လည်း server မှာ ဆက်လုပ်ပြီး ပြန်ဖွင့်ရင်
  ပြန်ချိတ်တယ်။ Quota/network ပြတ်ရင် ပြီးထားတဲ့ အဆင့်တွေ ပြပြီး
  "ဆက်လုပ်မယ်" (ပြီးထားတာ ထပ်မ run) / "အစက ပြန်စမယ်" / "ရပ်မယ်"
  ရွေးနိုင်တယ်။ Server restart လုပ်ရင်လည်း interrupted အဖြစ်
  ကျန်ပြီး resume ရွေးနိုင်တယ်။
- **TinyASR offline အသံထည့်**: Settings > အသံ မှာ Burmese pack
  (`models/my.tzf.gz`, ~34MB, Telegram TinyASR Apache 2.0,
  https://huggingface.co/TelegramMessenger/TinyASR) download/import
  လုပ်နိုင်တယ်။ TinyASR CLI ရှိရင် mic အသံကို offline စာပြောင်းပြီး
  composer ထဲ ထည့်ပေးတယ် (စစ်ပြီးမှ ပို့)။ CLI command template
  ပြင်လို့ရတယ်။ မတင်ရသေးရင် browser STT fallback။
- **ပြင်ဆင်ချက်များ**: memory.md လမ်းကြောင်း တစ်သမတ်တည်း
  (agent.py ဘေး + workspace နှစ်နေရာလုံး ဖတ်/ရေး)၊ workspace က
  key ဖိုင်တွေ (groq_keys စသည်) terminal/backup/git/library
  preview ကနေ ပိတ် (မဖျက်)၊ token diet (system prompt တို)၊
  fallback/light 20b အကြံပြု card၊ error log အမျိုးအစားခွဲ + ရှင်း။

## v0.10.1 layout fix

- Drawer ဖွင့်ရင် composer/tab bar/header ကို ဖျောက်ပြီး scrim နဲ့
  dim လုပ်တယ် — ထပ်နေတာ မရှိတော့ပါ။ Drawer ကိုယ်ပိုင် header
  (robot + Mr.A Agent + model + ပိတ်ခလုတ်) ပါတယ်။
- Drawer row တွေ ကျစ်လစ်တယ် (46px)၊ scroll ရပြီး အောက်ခြေ
  search/new ခလုတ်တွေ sticky ဖြစ်တယ်။
- Header နာမည်/model တစ်ကြောင်းတည်း ellipsis ဖြစ်တယ်။
- Overlay layer စနစ်တစ်ခု: tabbar < composer < header <
  banner < terminal panel < scrim < drawer < toast < PIN။
- ဖုန်းအသေး (360/390/412px) မှာ horizontal overflow မရှိအောင်
  ပြင်ထားတယ်။

## v0.11.0 compact systematic UI + Modes

User ပြတဲ့ compact chat design structure အတိုင်း ပြန်ဖွဲ့စည်းထားပါတယ်
(Mr.A branding/labels၊ တခြား logo မပါ)။

- **ကျစ်လစ်တဲ့ ပုံစံ**: neutral dark/light၊ 48px slim top bar
  (☰ Chat ▾ status dot ＋ ⤢ ▾ ••• ✕)၊ အောက်ခြေ tab bar မရှိတော့ပါ
  (Feed/Ideas/Goals/နောက်ခံ/Library/Skills/Settings က drawer မှာ)။
  ခလုတ်ကြီးတွေ မရှိပါ (32px icon၊ 36–44px row၊ 1px border)။
- **Composer**: boxed "မေးပါ… Ask anything" + အောက်ခြေ toolbar
  (＋ attach၊ Mode ▾၊ Model၊ ◎ Token၊ mic၊ ➤ send)၊ tag/file chip၊
  အောက်မှာ Chat / Local (Termux) environment strip။
- **Popover များ**: ＋ (Files and folders / Upload / Image /
  Workspace / Tag)၊ Mode (Interactive / Plan / Autopilot +
  Tool permissions Assisted/Auto/Strict)၊ Models
  (Auto/Primary/Fallback/Light/Local)၊ Token usage
  (ဒီ chat input/output၊ စုစုပေါင်း၊ cache၊ quota guard၊ cost)၊
  Environment (Local/LAN)၊ Start a session (chat + workspace
  search)၊ Recent conversations၊ ••• menu (Tool verbosity
  Minimal/Balanced/Detailed၊ Customize၊ Health)။
- **Mode များ**: Interactive = အဆင့်ဆင့် (အလုပ်တစ်ခု တစ်ခါ
  ခွင့်ပြုချက်)၊ Plan = အစီအစဉ် အရင်ပြပြီး ခွင့်ပြု/ပြင်/ပယ်မှ
  execute (plan မခွင့်ပြုခင် command မ run ပါ)၊ Autopilot =
  အစအဆုံး ကိုယ်တိုင်လုပ် (destructive/root ပဲ မေးမယ်၊ secret
  အမြဲ ပိတ်ထားတယ်)။ Strict ဆိုရင် command တိုင်း မေးမယ်။
- **Thinking**: ခေါက်သိမ်းနိုင်တဲ့ Thinking bar + verbosity
  အလိုက် အဆင့်ပြမှု (Minimal ဝှက်၊ Balanced အဓိက၊ Detailed
  အကုန် + output ဖွင့်ပြ)။
- Settings ၈ မျိုးအစား + search ကို compact list row ပုံစံ
  ပြင်ထားတယ်။ Task resume/TTS/TinyASR/security အကုန် ဆက်ပါတယ်။

## v0.11.1 Auto Voice + Setup Wizard

- **🔊 Auto Voice On/Off**: Composer toolbar မှာ Auto ခလုတ် ပါတယ်
  (Settings > အသံ မှာလည်း ရှိတယ်)။ **On** ဆိုရင် အဖြေပြီးတာနဲ့
  မြန်မာအသံနဲ့ တိုက်ရိုက် အလိုအလျောက် ဖြေမယ် (Edge Nilar/Thiha
  → Google → Browser fallback)။ **Off** ဆိုရင် အဖြေအောက်က 🔊
  နှိပ်မှပဲ အသံထွက်မယ် (manual ခလုတ် ဆက်ရှိတယ်)။ Default Off ပါ။
  အသံပြောနေတုန်း "🔊 အသံနဲ့ ဖြေနေတယ်" chip ပေါ်ပြီး နှိပ်ရင်
  ရပ်တယ်။ မေးခွန်းအသစ် ပို့ရင် / Stop နှိပ်ရင် / Off လုပ်ရင်
  အသံ ရပ်သွားမယ်။ History ပြန်ဖွင့်ရင် အသံ အလိုအလျောက် မထွက်ပါ။
- **🧰 Setup Wizard**: ⋯ menu > "Setup စစ်မယ်" (သို့မဟုတ် welcome
  card / Settings > System) မှာ အခြေအနေ ✓/⚠ + ပြီးစီးမှု % နဲ့
  တစ်နေရာတည်းမှာ စစ်နိုင်ပါတယ် —
  1. Edge TTS (`pip install edge-tts` — ခွင့်ပြုချက်ကတ်နဲ့ တပ်မယ်၊
     ပြီးရင် အသံစမ်းမယ်)
  2. TinyASR (Burmese pack download/import၊ CLI template၊
     အသံဖိုင် စမ်းမယ်)
  3. PIN လုံခြုံရေး (plain key ရှိရင် သတိပေးပြီး PIN ထားဖို့
     လမ်းညွှန်မယ်၊ အလိုအလျောက် encrypt မလုပ်ပါ)
  4. Fallback/Light (20b + Routing Auto — ခွင့်ပြုချက်နဲ့ ပြင်မယ်၊
     key pool အဟောင်း ပြန်သုံးမယ်)
  5. git + llama-cpp (`pkg install git llama-cpp -y` —
     ခွင့်ပြုချက်ကတ်နဲ့ တပ်မယ်၊ local .gguf အခြေအနေ ပြမယ်)
  6. Backup (zip လုပ်ပြီး download၊ key မပါ၊ restore ညွှန်ကြားချက် ပါ)
  Install/change တိုင်း အရင် ခွင့်ပြုချက်ကတ် ပြပြီး command အတိအကျ
  ပြပါတယ်။ Welcome card ကို "နောက်မှ" နဲ့ ဝှက်နိုင်ပြီး ⋯ menu က
  အချိန်မရွေး ပြန်ဖွင့်နိုင်ပါတယ်။
- Model နာမည် tooltip နဲ့ 360px ဖုန်းမှာ composer/environment
  strip မပြတ်အောင် ပြင်ထားပါတယ်။

## မနက်ဖြန် စမ်းရန် checklist (v0.11.1)

1. Zip download လုပ်ပြီး update command run ပါ၊ browser
   hard-refresh လုပ်ပါ။ Chat အဟောင်း/key/memory မပျောက်တာ စစ်ပါ။
2. Composer က **Auto Off** ခလုတ်ကို နှိပ်ပြီး **Auto On** လုပ်ပါ။
   မေးခွန်းတစ်ခု မေးပါ — အဖြေပြီးတာနဲ့ မြန်မာအသံ တိုက်ရိုက်
   ထွက်ရမယ်။ ပြောနေတုန်း chip နှိပ်ပြီး ရပ်တာ စမ်းပါ။
3. Auto **Off** ပြန်လုပ်ပြီး မေးပါ — အသံ မထွက်ရပါ။ အဖြေအောက်က
   🔊 နှိပ်မှ ဖတ်ပြတာ စမ်းပါ။
4. ⋯ menu > **Setup စစ်မယ်** ဖွင့်ပါ။ % နဲ့ ✓/⚠ စာရင်း စစ်ပါ။
5. Edge TTS ⚠ ဆိုရင် တပ်တဲ့ ခလုတ် နှိပ်ပါ — ခွင့်ပြုချက်ကတ်မှာ
   `pip install edge-tts` ပြတာ စစ်ပြီး ခွင့်ပြုပါ။ ပြီးရင်
   "အသံစမ်းမယ်" နှိပ်ပါ။
6. TinyASR: pack download (~34MB) လုပ်ပါ၊ CLI template စစ်ပါ၊
   mic နှိပ်ပြီး မြန်မာလို ပြောကြည့်ပါ (စာ composer ထဲ ဝင်ရမယ်)။
7. PIN: Setup ကနေ PIN ထားပါ (မှတ်မိမယ့် PIN ပဲ ထားပါ — မေ့ရင်
   encrypt ထားတဲ့ key တွေ ပြန်ထည့်ရမယ်)။
8. Fallback/Light ⚠ ဆိုရင် ခွင့်ပြုချက်ကတ်နဲ့ 20b + Routing Auto
   ပြင်ပါ။ Model popover မှာ Fallback/Light နာမည် စစ်ပါ။
9. git/llama-cpp ⚠ ဆိုရင် ခွင့်ပြုချက်ကတ်နဲ့ တပ်ပါ
   (`pkg install git llama-cpp -y`၊ အချိန်ကြာနိုင်တယ်)။
10. Backup ခလုတ် နှိပ်ပြီး zip download ရတာ စစ်ပါ။
11. Screenshot ပို့ပါ — မရတာ/မှားတာ ရှိရင် အဲဒီ screenshot နဲ့
    ပြောပါ။

## v0.12.0 Local Model Manager (GGUF + LiteRT-LM)

Settings > Local Model Manager (drawer > Local Models) မှာ tab ၃ ခု ရှိတယ်။

- **Installed**: `models/` + generic suggested folders (Downloads/Documents/Models) + Settings scan folders က `.gguf`/`.litertlm` တွေ scan ပြတယ်။ Activate / Test (tok/s) / Delete ရတယ်။ Device မူရင်းဖိုင်ကို အတည်ပြုချက်မပါဘဲ မဖျက်ပါ။
- **Store**: Mr.A Store catalog (`https://raw.githubusercontent.com/Mr-A-AI/mr-a-store/main/catalog.json`) က model/package တွေ download လုပ်နိုင်တယ်။ Progress/speed/cancel/resume (Range)/SHA256 စစ်တာ ပါတယ်။ Offline ဆို သိမ်းထားတဲ့ catalog ပြမယ်။
- **Import**: device path ကို Reference (နေရာမစား) သို့မဟုတ် Copy၊ file upload လည်း ရတယ်။ Header စစ်ပြီးမှ လက်ခံတယ်။

Format နှိုင်းယှဉ်:
- **GGUF + llama.cpp**: ရွေးစရာ model/quant များတယ်၊ Termux CPU မှာ သေချာအလုပ်လုပ်တယ် (`pkg install llama-cpp`)။
- **LiteRT-LM (.litertlm)**: Gemma ကို Android GPU မှာ ပိုမြန်နိုင်တယ်၊ catalog နည်းတယ်။ `pip install litert-lm` လိုပြီး Termux ARM wheel ရမရ မသေချာပါ — မရရင် GGUF သုံးပါ။ Backend cpu/gpu နဲ့ command template သတ်မှတ်နိုင်တယ်။

ဖုန်းထဲမှာ `gemma-4-E2B-it.litertlm` / `gemma-4-E4B-it.litertlm` ရှိပြီးသားဆိုရင် Import > scan လုပ်ပြီး Reference ထည့်ပါ (ထပ် download မလိုပါ)။


## v0.13.0 Portable product foundation

Public product အတွက် foundation ပြန်ချထားတယ် — ဖုန်းတစ်လုံးတည်းအတွက်
ပြင်ထားတဲ့ code မဟုတ်တော့ပါ။ Windows / macOS / Linux / Android
(Termux, ဖုန်း brand အမျိုးမျိုး) / tablet / Docker မှာ run နိုင်တယ်။

- **Platform layer**: OS/arch detect, OS-standard data/config/cache
  folders (Windows `%APPDATA%`, macOS Library, Linux XDG, Termux
  `~/.mr-a-agent`), shell ရွေးချယ် (PowerShell/cmd/bash/zsh/sh) +
  brain ကို shell syntax လမ်းညွှန်, package manager hint
  (pkg/winget/brew/apt...)။ Brand/app-specific path hardcode မရှိပါ —
  model scan folder က Settings (`model_scan_dirs`) / `MR_A_MODEL_DIRS`
  နဲ့ ကိုယ်တိုင် ထည့်ရတယ် (generic Downloads/Documents/Models ကို
  ရှိရင် scan တယ်)။
- **Data compatibility**: `config.json` က `agent.py` ဘေးမှာ ရှိပြီးသား
  install (ဖုန်း) က portable mode အတိုင်း data မရွေ့ဘဲ ဆက်သုံးတယ်။
  Install အသစ်က OS folder သုံးတယ်။ `MR_A_HOME` စတဲ့ env override ရှိတယ်။
- **Engine adapters**: Cloud / Ollama / LM Studio / llama.cpp GGUF /
  LiteRT-LM — detect/ready/install-guide/health ပုံစံတူ။
- **Product**: config schema v2 + migration, structured `app.log`
  (JSON, redacted) + error codes, မြန်မာ/English language switch,
  accessibility (focus/reduced-motion/aria), backup export+import,
  Store catalog update check, LICENSE placeholder +
  THIRD_PARTY_NOTICES + PRIVACY (local-first)။
- **Run everywhere**: `start.sh` / `start.bat` / `start.ps1` /
  `Makefile` / `Dockerfile` + `docker-compose.yml` (localhost only),
  `INSTALL.md` platform အလိုက်, `ARCHITECTURE.md`, CI matrix
  (`.github/workflows/test.yml`: Windows/macOS/Linux × Python
  3.10/3.12 compile+platform+selftest)။
- စစ်ရန်: `python agent.py --platform` · `--health` · `--selftest`

## v0.13.1 Access code / PIN prompt fix
- 401 ကို reason ခွဲတယ်: `access_code` (LAN code လို) နဲ့ `locked_pin`
  (PIN app lock) — JSON `reason` + `X-Auth-Reason` header။
- PIN lock ဖြစ်နေရင် Access code prompt မပေါ်တော့ဘူး၊ PIN overlay ပဲ
  ပေါ်တယ်။ Localhost (code မလို) မှာ stale access_code ကို ရှင်းတယ်။
- Access code မှန်လည်း PIN lock ကို ကျော်လို့မရတော့ဘူး။

## v0.13.2 Local model / Store fix
- `.litertlm` validator က real magic `LITERTLM` + version (uint32 LE) +
  header-end ကို စစ်တယ် — Gemma-4 E2B/E4B ကို ပျက်နေတယ်လို့ မပြောတော့ဘူး။
  Magic မှား/ဖိုင်ပြတ်ရင် အကြောင်းရင်း အတိအကျ ပြတယ်။
- Local Models က Settings category သီးသန့် **Local Models & Store**
  ဖြစ်သွားပြီး Drawer က နှိပ်ရင် တန်းပွင့်တယ် (Installed/Store/Import)။
- Store catalog fetch မရရင်တောင် app ထဲပါ package ၁၁ ခု စာရင်း +
  Download ခလုတ်တွေ ပေါ်တယ် (download က internet လိုတယ်)။
- Engine card အမြဲပေါ်တယ်: llama.cpp / LiteRT-LM ရှိ/မရှိ + တပ်တဲ့
  ခလုတ် (အတည်ပြုပြီးမှ run)။ Activate မှာ engine မရှိရင် toast
  သက်သက်မဟုတ်ဘဲ လမ်းညွှန် card ပြတယ်။

## v0.14.0 True Offline Mode

- Offline detection (browser events + server probe), 📴 Offline pill/banner,
  composer မှာ `Local • Offline`, token 0။
- Offline / cloud quota / network error ဆိုရင် active local GGUF/LiteRT-LM
  model ကို အလိုအလျောက် ဆက်သုံးတယ် (journal note, ပြီးထားတဲ့ အဆင့်
  ထပ်မ run)။ Cloud ကို offline မှာ လုံးဝ မခေါ်ပါ။
- Local model မရှိသေးရင် setup card: internet တစ်ခါဖွင့်ပြီး
  Local Models > Store > Qwen2.5 1.5B GGUF (~1.12GB) download,
  llama-cpp တပ်, Activate + Test။ ပြီးရင် offline အမြဲ ရပါတယ်။
- Offline readiness checklist + "Offline စမ်းမယ်" (cloud block ပြီး
  local prompt စမ်း), web tools offline ပိတ်, TTS browser fallback,
  TinyASR offline STT, PWA app-shell cache (API cache မလုပ်)။
- Download resume (.part) + ပြီးရင် Activate prompt။

## v0.15.0 Robust Download Manager

- **Parallel queue**: တစ်ပြိုင်တည်း default ၃ ဖိုင် (1–8 ပြင်လို့ရ),
  Store မှာ package အများကြီး ရွေးပြီး "အကုန် download" နှိပ်နိုင်တယ်။
  တစ်ခုချင်း progress %/MB/speed/ETA + Pause/Resume/Cancel/Retry +
  priority ↑↓။
- **Auto ပြန်ချိတ်**: လိုင်းပြတ်/timeout/5xx ဆိုရင် exponential backoff
  နဲ့ အလိုအလျောက် ပြန်ချိတ်ပြီး `.part` ရပြီးသား byte အတိအကျကနေ
  Range resume လုပ်တယ် — အစက ပြန်မစပါ။ Retry အကြိမ်
  အကန့်အသတ်မရှိ (default) / ကန့်သတ်လို့လည်း ရတယ်။
- **Background**: server-side thread တွေမို့ browser ပိတ်/chat ပြောင်း
  လည်း download ဆက်ပြေးတယ်။ `models/downloads.json` journal မှာ
  သိမ်းထားလို့ server restart လုပ်ရင် မပြီးသေးတာတွေ disk ပေါ်က
  byte အတိအကျကနေ အလိုအလျောက် ဆက်ဆွဲတယ်။ Termux wake-lock
  download နေတုန်း အလိုအလျောက် ကိုင်ထားတယ်၊ Drawer badge +
  ပြီးရင် notification/toast ပြတယ်။
- **Segmented**: 8MB အထက် ဖိုင်ကြီးတွေကို Range ရရင် ၄ ပိုင်း
  (1–8) ခွဲဆွဲပြီး merge + SHA256/header စစ်တယ်။ Segment တစ်ခုချင်း
  resume ရတယ်၊ Range မရတဲ့ server ဆိုရင် single-stream fallback။
- Server ဖိုင် ပြောင်းသွားရင် (ETag/size) အဲဒီဖိုင်တစ်ခုပဲ အစက
  ပြန်ဆွဲပြီး note ပြတယ်။ Cancel မှာ `.part` ထားမယ်/ဖျက်မယ်
  ရွေးနိုင်တယ်။ Bandwidth limit (KB/s) setting ပါတယ်။


## v0.15.1 Duplicate-download prevention
Store catalog, models/, scanned device folders, imported references and
the download queue/.part files are identity-matched by package id,
filename, format, size (3% tolerance for approximate catalog sizes) and
sha256 when available. Existing packages show "✓ ရှိပြီးသား" with
location/size plus Activate/Test; Download is disabled (only explicit
"ထပ် download" with confirm re-downloads). Download-all skips existing
with a summary, the queue API rejects duplicates with a reason, partial
.part files resume instead of restarting, and same-filename
size/sha conflicts warn and ask first. Scanned Gemma .litertlm files
match their Store packages.

## v0.16.0 AI Edge model family

MedGemma 2 E4B (medical, gated HAI-DEF, RAM 4-5GB) + EmbeddingGemma BioMed/2 (embedding, RAG/Decision) Store packages with gated badge, terms link, HF token secure field (never in chat). Model roles: chat / embedding / medical separate — embedding is not a chat brain. Offline Docs RAG (workspace/docs txt/md/pdf, chunk, embedding adapter via embed_url, TF-IDF fallback, citations) + Decision Lab (Boolean/Choice/Score prototype similarity). Medical disclaimer + sources required. Termux litert-lm/MediaPipe availability uncertain; TF-IDF fallback works today.
