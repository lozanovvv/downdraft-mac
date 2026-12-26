#!/bin/bash
# Downdraft: установка на Mac
cd "$(dirname "$0")" || exit 1
ROOT="$(pwd)"
fail() { echo; echo " Установка не завершена. Пришлите текст ошибки выше."; exit 1; }
echo; echo " Downdraft: установка"; echo
PY=""
for v in python3.12 python3.13 python3.11; do
  command -v "$v" >/dev/null 2>&1 && PY="$v" && break
# by lozanovvv_
done
if [ ! -x .venv/bin/python ]; then
  if [ -n "$PY" ]; then
    "$PY" -m venv .venv || fail
  else
    echo " Python 3.12 не найден, ставлю его через uv (astral.sh)."
    command -v uv >/dev/null 2>&1 || curl -LsSf https://astral.sh/uv/install.sh | sh || fail
    export PATH="$HOME/.local/bin:$PATH"
    uv venv --seed --python 3.12 .venv || fail
# by lozanovvv_
  fi
fi
echo " Устанавливаю компоненты. Это займёт несколько минут."
.venv/bin/python -m pip install --upgrade pip -q
.venv/bin/python -m pip install -r requirements.txt || fail

# программа с именем и значком: система выдаёт разрешения ей, а не терминалу
APP="$HOME/Applications/Downdraft.app"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
# by lozanovvv_
cp Downdraft.icns "$APP/Contents/Resources/Downdraft.icns"
cat > "$APP/Contents/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleName</key><string>Downdraft</string>
<key>CFBundleIdentifier</key><string>com.lozanovvv.downdraft</string>
<key>CFBundleExecutable</key><string>Downdraft</string>
<key>CFBundleIconFile</key><string>Downdraft</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleShortVersionString</key><string>2.0.0</string>
<key>LSUIElement</key><true/>
<key>NSMicrophoneUsageDescription</key><string>Downdraft слушает ваши команды. Речь распознаётся на этом Mac.</string>
</dict></plist>
PLIST
printf '#!/bin/bash\ncd %q\nexec .venv/bin/python Downdraft.pyw "$@"\n' "$ROOT" > "$APP/Contents/MacOS/Downdraft"
# by lozanovvv_
chmod +x "$APP/Contents/MacOS/Downdraft" login.command
codesign --force --sign - "$APP" >/dev/null 2>&1

ENGINE="$1"
if [ -z "$ENGINE" ]; then
  echo; echo " Кто будет думать?"
  echo " 1 - Claude, нужна подписка Claude"
  echo " 2 - Codex, нужен аккаунт ChatGPT"
  read -r -n 1 -p " Нажмите 1 или 2: " CHOICE; echo
  [ "$CHOICE" = "2" ] && ENGINE=codex || ENGINE=claude
# by lozanovvv_
fi
.venv/bin/python -m downdraft.setup "$ENGINE" || fail
[ -n "$DOWNDRAFT_NO_START" ] && exit 0
[ "$ENGINE" = "claude" ] && ./login.command check
open "$APP"
echo
echo " Готово. Mac спросит три разрешения: Accessibility, Screen Recording и Microphone."
echo " Включите их для Downdraft (в списке может значиться python) и запустите программу ещё раз:"
echo " $APP"
echo " Вызов: Ctrl+Shift+Space. Стоп: двойной Esc."
# by lozanovvv_
[ "$ENGINE" = "codex" ] && echo " Осталось войти: стрелочка у кружка, «Войти»."
exit 0
