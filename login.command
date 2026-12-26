#!/bin/bash
# Вход в Claude по подписке, by lozanovvv_
cd "$(dirname "$0")" || exit 1
unset ANTHROPIC_API_KEY
CC="$(ls -d .venv/lib/python3.*/site-packages/claude_agent_sdk/_bundled/claude 2>/dev/null | head -1)"
[ -z "$CC" ] && echo " Claude не установлен. Запустите install.command." && exit 1
[ "$1" = "check" ] && "$CC" auth status >/dev/null 2>&1 && exit 0
echo " Откроется браузер. Войдите в аккаунт Claude с подпиской."
"$CC" auth login
