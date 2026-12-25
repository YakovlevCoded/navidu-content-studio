# Navidu Content Studio

**Находите вирусные идеи. Создавайте свой контент. Публикуйте в своих соцсетях** · **Find viral ideas. Create original content. Publish everywhere.**

[Русский SKILL.md](skills/navidu-content-studio-ru/SKILL.md) · [English SKILL.md](skills/navidu-content-studio-en/SKILL.md)

Публикация только в поддерживаемые каналы после подтверждения. Publishing is limited to supported channels after approval.

## Быстрый старт

Скачайте один файл на своём языке через Raw и приложите к чату с вашим ИИ. Для агента с поддержкой навыков установите папку одной локализации по инструкции ниже. Для черновиков не нужны регистрация в Navidu, карта, ключи или платный API. Для поиска нужен доступ к открытым страницам. Без него вставьте свои данные.

> Запусти Navidu Content Studio. Моя ниша футбольное закулисье, зрители болеют за местный клуб. Проверь свежие YouTube Shorts, включая @FCBarcelona. Предложи три сценария, версии для Telegram и YouTube и план. Ничего не публикуй.

> Без поиска. Возьми мой урок «Перед съёмкой положи шарф команды на скамейку. Сними один и тот же план до и после игры». Дай три сценария, посты для ВК и Telegram и расписание.

Выберите идею и дайте пример своего стиля. Для видео понадобятся свои кадры и редактор либо отдельно согласованный инструмент. Утренняя сводка по трендам, идеям и согласованию создаётся по запросу. [Подключить Navidu](https://navidu.app/ru/agents/) можно отдельно для проверки каналов, предпросмотра и публикации после подтверждения.

## Quick start

Download one file using Raw and attach it to your own AI chat. For agents supporting skills, install one language folder as shown below. Drafting needs no Navidu account, card, keys or paid API. Discovery requires access to public pages. Supply your own data when browsing is unavailable.

> Run Navidu Content Studio for local football fans. Search recent behind-the-scenes football Shorts including @FCBarcelona. Give me three scripts, YouTube and Telegram versions and a draft plan. Do not publish.

> Skip discovery. Use my lesson “Place a team scarf on the bench. Film the same shot before and after the game.” Write three scripts, posts for LinkedIn and Telegram and a schedule.

Choose an idea and supply a style sample. Producing a video requires owned footage and an editor or a separately approved tool. Request a one-page morning brief for trends, ideas and approvals. [Connect Navidu](https://navidu.app/agents/) separately for channel checks, previews and publishing after approval.

## Установка в Codex / Codex installation

Выберите `ru` или `en`. В новом чате вызовите `$navidu-content-studio-ru` или `$navidu-content-studio-en`. Choose one language, then start a fresh chat and invoke the corresponding skill. The command refuses to overwrite an existing folder.

```sh
git clone https://github.com/YakovlevCoded/navidu-content-studio.git
cd navidu-content-studio
lang=ru
dest="${CODEX_HOME:-$HOME/.codex}/skills/navidu-content-studio-$lang"
mkdir -p "$(dirname "$dest")" && mkdir "$dest" && cp "skills/navidu-content-studio-$lang/SKILL.md" "$dest/"
```

## Проверка / Verification

Кандидату от 0 до 168 часов включительно, просмотров не менее 1 000 000 и строго больше медианы 5–10 предыдущих сопоставимых роликов того же аккаунта и площадки. История может быть старше недели. Кратность по убыванию, затем свежее выше. Ноль в знаменателе, неполные данные и сомнительные даты оставляем отдельно. Пустая выдача допустима.

A candidate must be 0–168 hours old inclusive, have at least 1,000,000 views and strictly exceed the median of 5–10 comparable earlier videos by the same account on the same platform. History can be older. Sort by multiple, then freshness. Keep missing evidence, ambiguous dates and zero medians unverified. Empty results are valid.

**Исторический пример / Historical sample.** [FC Barcelona Shorts](https://www.youtube.com/@FCBarcelona/shorts), 2026-12-25 UTC. Сбор / collected 16:13:50–16:14:54, проверка / checked 16:15. Открытые карточки клуба вне игровых хайлайтов и промо, ограниченная выборка по метаданным. Public club moments outside match highlights and promotions, a limited metadata sample. Raw counts were captured on watch pages. Opening lines and footage were unavailable for analysis.

| Short | UTC published | Views | n | Median | × |
|---|---|---:|---:|---:|---:|
| [A](https://www.youtube.com/shorts/DCTUdDyVYmY) | 2026-12-19 20:48:12 | 1,412,626 | 5 | 241,738 | 5.84 |
| [B](https://www.youtube.com/shorts/dar8pI-vI38) | 2026-12-20 22:00:07 | 1,062,644 | 7 | 241,738 | 4.40 |

База A / A baseline, UTC 19 Dec [20:19:09](https://www.youtube.com/shorts/X-BD2zGsdFI) 241,738 · [19:11:32](https://www.youtube.com/shorts/TxYKGqPtaNs) 521,210 · [18:42:50](https://www.youtube.com/shorts/o414noYgWPY) 313,655 · 18 Dec [23:00:07](https://www.youtube.com/shorts/ddd3SYsRucg) 140,136 · [21:00:03](https://www.youtube.com/shorts/4geHEh5w4_Q) 111,636. База B / B baseline adds A and [20 Dec 13:00:26](https://www.youtube.com/shorts/27vmG0tsm60) 92,083.

**Гипотеза для своего ролика / Original hypothesis.** «Кто первым приходит на пустой стадион?» Общий план пустой трибуны, руки волонтёра с флагом, тот же сектор перед матчем. “Who arrives first at an empty stadium?” Start with empty seats, cut to a volunteer hanging a flag, then return to the same section before kickoff. Test whether viewers stay for the reveal. This idea is original. View counts alone cannot explain performance.

**Сквозной пример цветочной мастерской / Complete florist example.** [Три ракурса, раскадровка, ВК и Telegram](skills/navidu-content-studio-ru/SKILL.md#пример-от-темы-до-согласования) · [Three openings, storyboard, Telegram and LinkedIn](skills/navidu-content-studio-en/SKILL.md#worked-example-from-topic-to-approval).

## Ограничения / Limits

Поиск зависит от открытой разметки, региона и инструментов чата. При недоступности метрик в YouTube, Reels, TikTok или VK Клипы используйте ручной ввод или выгрузку. Не обходите вход и ограничения. Навык не работает в фоне. Для Navidu MCP нужны авторизация и доступный тариф. Видеозаявка Studio обрабатывается вручную, стоимость и передача материалов требуют отдельного согласия.

Search depends on public markup, region and chat tools. Use manual data or exports for inaccessible metrics on YouTube, Reels, TikTok or VK Clips. Stop on blocks or sign-in requirements. There is no background process. Navidu MCP needs authorization and an eligible plan. Studio video requests are handled manually and require separate price and submission approval.

**Тесты / Tests.** Python 3.9+, standard library, offline. Run `python3 tests/test_content_studio.py` to exercise the code in both Markdown files. The chat instructions also work without Python.

**Источник идеи процесса / Workflow inspiration.** [YouTube Short WoHpgTRwazM](https://youtube.com/shorts/WoHpgTRwazM). Original instructions and implementation. No third-party video, audio or code included.

Методические ориентиры / Workflow references from Blotato ContentSkills: [repurpose](https://github.com/blotato/contentskills/tree/main/skills/repurpose), [viral-hooks](https://github.com/blotato/contentskills/tree/main/skills/viral-hooks), [make-video](https://github.com/blotato/contentskills/tree/main/skills/make-video). The florist examples are original.
