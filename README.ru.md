<p align="center"><a href="README.md">English</a> · <b>Русский</b></p>

<p align="center"><img src="docs/banner.ru.png" alt="Downdraft" width="100%"></p>

<p align="center">
<b>Агент, который начинает работать, пока вы ещё говорите.</b><br>
Видит экран, щёлкает, печатает, открывает программы и отвечает голосом. Говорите свободно или держите <kbd>правый Option</kbd>.<br>
Написан на Python с нуля. Интерфейс и команды на русском и английском.
</p>

<table align="center">
<tr>
<td align="center" width="25%"><h3>11</h3>ИИ на выбор<br><sub>Claude, Codex, Gemini, DeepSeek, Grok…</sub></td>
<td align="center" width="25%"><h3>8</h3>бесплатных нейроголосов<br><sub>4 русских и 4 английских, прямо на Mac</sub></td>
<td align="center" width="25%"><h3>0</h3>паролей, введённых за вас<br><sub>это всегда делаете вы</sub></td>
<td align="center" width="25%"><h3>0 ₽</h3>сверх того, что у вас уже есть<br><sub>с подпиской или бесплатным лимитом</sub></td>
</tr>
</table>

<p align="center"><img alt="version 2.3.0" src="https://img.shields.io/badge/version-2.3.0-ff9f6b?style=flat-square"> <img alt="macOS 13+ Apple silicon | Intel" src="https://img.shields.io/badge/macOS_13+-Apple_silicon_%7C_Intel-3f7391?style=flat-square"> <img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3f7391?style=flat-square"> <img alt="license MIT" src="https://img.shields.io/badge/license-MIT-5b6b76?style=flat-square"> <a href="https://github.com/lozanovvv/downdraft-mac/actions"><img alt="tests" src="https://github.com/lozanovvv/downdraft-mac/actions/workflows/test.yml/badge.svg"></a></p>

<p align="center"><a href="https://github.com/lozanovvv/downdraft-mac/releases/latest/download/Downdraft-Setup.dmg"><img alt="DOWNLOAD FOR MAC" src="https://img.shields.io/badge/DOWNLOAD_FOR_MAC-ff8a4c?style=for-the-badge&logo=apple&logoColor=white"></a> <a href="https://github.com/lozanovvv/downdraft-win"><img alt="WINDOWS VERSION" src="https://img.shields.io/badge/WINDOWS_VERSION-17222b?style=for-the-badge"></a></p>

<p align="center"><sub>Сделал один человек: lozanovvv_</sub></p>

> [!WARNING]
> **Не запускайте Downdraft рядом с играми с античитом.** Он программно нажимает клавиши и двигает мышь, а античит может счесть это читом и забанить аккаунт. Сначала закройте программу через значок.

> [!IMPORTANT]
> **Снимки экрана уходят тому ИИ, который выполняет задачу.** Распознавание речи и голос остаются на вашем компьютере. Бесплатный Gemini использует полученное для улучшения продуктов Google. Закройте то, что показывать нельзя.

## Что умеет

| Скажите | Он сделает |
|---|---|
| «Открой Заметки и напиши список покупок» | откроет программу ещё до конца фразы, затем напечатает |
| «Какая погода в Дубае?» | найдёт, ответит голосом и закроет страницу |
| «Скажи, когда закончится загрузка» | будет следить за окном, даже если его закрыли |
| «Покажи, где включить тёмную тему» | обведёт место на экране, но нажимать не станет |
| «Зажми W на три секунды» | удержит клавишу и отпустит по слову «стоп» |
| «Ответь Илье, что я опоздаю» | напишет и спросит перед отправкой |

## Несколько ИИ сразу

Выберите основной и любое число запасных. Когда лимит кончается, следующий ИИ берёт ту же задачу с того же места и знает, что уже сделано, поэтому второго письма не будет. Через полчаса снова пробуется основной.

| ИИ | Как подключается | Цена |
|---|---|---|
| **Claude** | ваша подписка Claude или API-ключ Anthropic | входит в подписку; по ключу платно |
| **Codex** | ваш аккаунт ChatGPT или API-ключ OpenAI | входит в тариф; по ключу платно |
| **Gemini** | ключ из Google AI Studio | бесплатный лимит |
| **DeepSeek**, **Grok**, **Qwen**, **Kimi**, **GLM**, **Mistral** | ваш ключ этого сервиса | платно, с вашего баланса в нём |
| **OpenRouter** | ключ, только бесплатные модели | бесплатный лимит |
| **Ollama** | работает на вашем компьютере | бесплатно, без лимитов |

Ключи лежат в хранилище паролей системы, а не в файлах.

Платные сервисы берут деньги за каждый запрос, поэтому поставьте лимит расходов в их личном кабинете.

## Голоса

Ответы звучат прямо на вашем компьютере, на языке ответа. Четыре голоса: Айдар, Ксения, Евгений и Бая. Они обучены именно на русском и сами ставят ударения. Английский текст читает английская пара: Alex, Sarah, James, Olivia. Можно выбрать голос системы или выключить.

## Установка

<p align="center"><img src="docs/installer.ru.png" alt="Установщик" width="100%"></p>

1. [Скачайте Downdraft-Setup.dmg](https://github.com/lozanovvv/downdraft-mac/releases/latest/download/Downdraft-Setup.dmg), откройте и запустите Downdraft Setup.
2. Первый запуск macOS заблокирует: у файла нет платной подписи Apple. Откройте System Settings, Privacy & Security, и нажмите **Open Anyway**.
3. Выберите язык, ИИ, голос и настройки.
4. Разрешите **Accessibility**, **Screen Recording** и **Microphone** для Downdraft (в списке может значиться python) и запустите программу ещё раз.
5. Нажмите <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Space</kbd> и говорите.

> [!NOTE]
> Версия для Mac новая. Если что-то не работает, напишите в Issues. Установщик собирает [GitHub Actions](https://github.com/lozanovvv/downdraft-mac/actions) из этого кода.

**Обновления ставятся сами.** Downdraft смотрит релизы этого репозитория, сверяет сумму SHA-256, ждёт, пока вы десять минут им не пользуетесь, и перезапускается. Если новая версия не запустилась, вернётся прежняя. Выключается в настройках, «Ещё».

## Управление

| | |
|---|---|
| <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Space</kbd> | показать или скрыть |
| <kbd>правый Option</kbd> | говорить, пока держите, в режиме «Говорить по кнопке» |
| <kbd>Esc</kbd> <kbd>Esc</kbd> | остановить сразу |
| подвигать мышь | перехватить управление, агент подождёт |
| стрелочка у кружка | настройки: ИИ, модель, как долго думает, голос, микрофон |

## Чего он не сделает

- Не введёт пароли, номера карт и коды.
- Не оплатит без вопроса, даже когда включено «Всё разрешать».
- Не отправит, не удалит, не установит и не выдаст доступ без вопроса, если вы сами не включили «Всё разрешать».
- Не нажмёт собственные кнопки.

## Подробнее

- [Полное руководство](docs/GUIDE.ru.md)
- Код под лицензией MIT. Голоса скачиваются отдельно: Silero 5.6 для русского (CC BY-NC-SA 4.0, только некоммерческое использование), Supertonic 3 для английского (OpenRAIL-M).
- Проект не связан ни с одним из названных сервисов ИИ.

<p align="right"><sub>by lozanovvv_</sub></p>
