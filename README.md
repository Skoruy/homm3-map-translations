# HoMM3 Map Translations

**English** · [Русский](#русский) · [中文](#中文)

A hub of **Heroes of Might and Magic III** maps and campaigns translated between **English, Russian and Chinese**, ready to play.

Many people can read a foreign language well enough, but a big campaign or a story-heavy map is more fun to read in your own. Chinese players get English and Russian maps in Chinese, Russian speakers get Chinese and English maps in Russian, and so on. Every map is kept in its original language too, so the hub is a full library: each map in every language it exists in, with its creator credited.

## Maps

<!-- maps -->
| Map | Type | Version | Author | English | Русский | 中文 |
|---|---|---|---|---|---|---|
| [Crapcore](maps/crapcore/) | Single map (G, 252×252, two levels) | HotA | unknown (contact in the map's text) | [original](maps/crapcore/en/) | [✔](maps/crapcore/ru/) |  |
| [Noble Nemesis](maps/noble-nemesis/) | Single map (G, 252×252, two levels) | HotA | unknown | [original](maps/noble-nemesis/en/) | [✔](maps/noble-nemesis/ru/) |  |
| [Chronicles of Wandering Swordsman (萍踪侠影录)](maps/wandering-swordsman/) | Campaign (4) | SoD | 大耳老师 (unconfirmed) | [✔](maps/wandering-swordsman/en/) | [✔](maps/wandering-swordsman/ru/) | [original](maps/wandering-swordsman/zh/) |
<!-- /maps -->

Ready-made zips are in [Releases](../../releases).

## How to play
1. Download the `.h3c` (campaign) or `.h3m` (single map) in your language, or the original.
2. Copy it into the game's `Maps` folder.
3. Campaign: **New Game → Campaign → Custom Campaign**. Single map: **New Game → Single Scenario**.

You need *Shadow of Death* or later (Complete, HD Edition, Horn of the Abyss). The game shows text in its own code page:
- English maps are plain ASCII and work on any install.
- Russian maps need a Russian (CP1251) install.
- Chinese maps need a Chinese (GBK) install.

## Requests and fixes
- **Want a map translated?** Open an issue with a link and the languages you want, or translate it yourself, with AI or by hand ([Translate a map](#translate-a-map)).
- **Bad line or typo?** Every map folder has `strings.<lang>.json` (original line → translation), so a fix is a one-line edit. Issues and PRs are welcome.

## Translate a map
[`tools/h3c_tr.py`](tools/h3c_tr.py) replaces the text in `.h3c` campaigns and `.h3m` maps and leaves every other byte as it was. It needs only Python 3, with no dependencies, and it has been tested on 492 maps and campaigns (RoE, SoD, HotA).

| Path | What |
|---|---|
| `maps/<slug>/<src>/` | the original files, unchanged |
| `maps/<slug>/<lang>/` | the translated files, one folder per language |
| `maps/<slug>/strings.<lang>.json` | original line → translation |
| `maps/<slug>/map.json`, `README.md` | title, type, game version, author; story and credits |
| `tools/h3c_tr.py` | the tool |

### Quickstart with an AI agent
Open Claude Code, or another coding agent that can run commands and use GitHub, and paste this prompt with the first three lines filled in:

```text
Map file or link: <path or URL of the .h3m / .h3c>
Original language: <en | ru | zh>
Translate into: <for example: en, ru>

Fork and clone https://github.com/Skoruy/homm3-map-translations, read CONTRIBUTING.md
and follow it step by step: put the original in maps/<slug>/<lang>/, extract the text,
translate every line (official HoMM3 names, keep {...} and @...@ markup, consistent
names in a glossary), build, run check until every part is ok, add map.json and
the map's README with credits to the author, refresh the table in README.md,
and open a pull request. Tell me the PR link and anything you were unsure about.
```

Before you start, find out who made the map, so they can be credited. Pull requests are reviewed before merging.

### Quickstart by hand
Here a Chinese (`zh`) map is translated into Russian (`ru`):

```sh
git clone https://github.com/Skoruy/homm3-map-translations && cd homm3-map-translations
mkdir -p maps/<slug>/zh && cp /path/to/original.h3m maps/<slug>/zh/ && cd maps/<slug>
python3 ../../tools/h3c_tr.py scan    zh/* --src zh -v         # preview what will be picked up as text
python3 ../../tools/h3c_tr.py extract zh/* --src zh --lang ru  # creates strings.ru.json, values empty
# translate the values in strings.ru.json (leave anything that is not real text empty)
python3 ../../tools/h3c_tr.py build   zh/* --src zh --lang ru  # writes ru/*.h3m
python3 ../../tools/h3c_tr.py check   zh/* --src zh --lang ru  # proves only the text changed
```

Then add a `map.json` (title, type, `format` such as `SoD` or `HotA`, `source` language, author) and a `README.md` for the map, run `python3 tools/h3c_tr.py status --readme README.md` from the repository root to refresh the table above, and open a pull request.

- Translation files are keyed by the original line. A new target language is just another `strings.<lang>.json`, and you can translate from whichever existing translation you read best.
- Keep the game's markup: `{...}` is yellow highlight, and `@...@` tags must stay.
- Supported languages: `en de fr es it pt pl cs hu ru uk bg zh zh-TW ja ko`. Adding one is one line in `LANGS`.

[CONTRIBUTING.md](CONTRIBUTING.md) has the full rules for translators, the `map.json` format, the batch helpers for big maps, and how to add a language.

### How it works
- A `.h3c` is several gzip blocks joined together: the campaign header, then one `.h3m` per scenario.
- Every text field is stored as a `uint32` length followed by the bytes, and the game reads the file straight through with no offset tables. So a string can be replaced with one of any length, as long as its length prefix is updated.
- Text is found by heuristic: a plausible length prefix whose bytes decode in the source language's code page and read like text in its script. Resource names (`*.def` sprites, embedded `*.h3m` names) are never touched.
- For alphabetic sources, random bytes can occasionally pass for a short word. `extract` only collects candidates, untranslated entries are left as they are, and `check` lists any short or odd source string that got a translation.

## Credits and rights
Every map belongs to its creator. This is an unofficial, non-commercial fan library: originals are stored unchanged, translations change only the text, and creators are credited on each map page. **Map authors:** if you want your map credited differently or removed, open an issue and it will be done.

---

## Русский

Карты и кампании **Heroes of Might and Magic III**, переведённые между **английским, русским и китайским**: скачал и играешь.

Даже если вы неплохо знаете английский, большую кампанию или карту с длинными текстами приятнее читать на родном языке. Здесь китайские и английские карты на русском, русские и английские на китайском, и так далее. Оригинал каждой карты тоже хранится здесь, так что это полноценная библиотека. Авторы указаны на странице каждой карты.

**Как играть:** скопируйте `.h3c` (кампания) или `.h3m` (одиночная карта) в папку `Maps` игры.
- Кампания: **Новая игра → Кампания → Пользовательская кампания**.
- Одиночная карта: **Новая игра → Одиночный сценарий**.

Для русских карт нужна русская версия игры (CP1251).

Хотите перевод карты или нашли опечатку? Создайте issue. Можно перевести карту и самому, с помощью ИИ: готовый промт в разделе [Quickstart with an AI agent](#quickstart-with-an-ai-agent). Авторы карт: если хотите изменить подпись или убрать карту, создайте issue, и это будет сделано.

## 中文

**英雄无敌3** 地图与战役的 **中文、英文、俄文** 互译合集，下载即玩。

很多优秀的地图因为语言障碍而鲜为人知。在这里，中国玩家可以玩到翻译成中文的英文和俄文地图，其他玩家也能用母语游玩中国作者的作品。每张地图的原版也一并收录，并注明原作者。

**游玩方法：** 将 `.h3c`（战役）或 `.h3m`（单人地图）复制到游戏的 `Maps` 文件夹。
- 战役：新游戏 → 战役 → 自定义战役。
- 单人地图：新游戏 → 单人剧本。

中文地图需要中文版游戏（GBK）。

想翻译某张地图，或发现错误？欢迎提交 issue。也可以用 AI 自己翻译，提示词见 [Quickstart with an AI agent](#quickstart-with-an-ai-agent)。原作者如希望更改署名或删除地图，请提交 issue，我们会立即处理。
