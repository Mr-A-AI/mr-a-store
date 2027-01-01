# Termux

Termux (Android) မှာ အလုပ်လုပ်တဲ့အခါ ဒါတွေ သိထားပါ။

- Command တွေကို တစ်ကြောင်းတည်း (one-line) ရေးပါ။ Multi-line paste က prompt တွေနဲ့ ရှုပ်နိုင်တယ်။
- Package: `pkg install <name> -y`, `pkg list-installed`, `pkg search <name>`။ Install/update က ပြုပြင်မှုမို့ ခွင့်ပြုချက် လိုတယ်။
- Python: `python` / `python3`။ Zip ဖြည်ရန်: `python -m zipfile -e file.zip .`
- Download folder: `/storage/emulated/0/Download/`။ `~/storage` က မပြရင် ဒီ path တိုက်ရိုက် သုံးပါ။
- Termux:API (Termux:API app + `pkg install termux-api` လိုတယ်):
  - Battery: `termux-battery-status`
  - Clipboard ဖတ်: `termux-clipboard-get`၊ ရေး: `termux-clipboard-set "text"`
  - Notification: `termux-notification --title "T" --content "C"`
  - Toast: `termux-toast "text"`
  - Vibrate: `termux-vibrate`
  - Torch: `termux-torch on` / `termux-torch off`
  - Location: `termux-location`
  - SMS ပို့ (ခွင့်ပြုချက် အရင်တောင်း): `termux-sms-send -n <number> "text"`
- Port ကိုင်ထားရင်: `pkill -f agent.py; sleep 1; python agent.py`
- အားသွင်းကြိုး/USB စစ်ရန်: `termux-usb -l`၊ ADB: `adb devices` (`pkg install android-tools`)။
- Root ရှိရင် `su -c '...'` သုံးနိုင်တယ်၊ အမြဲ ခွင့်ပြုချက် လိုတယ်။
- Local model: `pkg install llama-cpp` ပြီးရင် `llama-server` ရတယ်။ Model က `.gguf` ဖိုင်။
