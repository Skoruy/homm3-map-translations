# HoMM3 Map Translations

**English** · [Русский](#русский) · [中文](#中文)

A hub of **Heroes of Might and Magic III** maps and campaigns translated between **English, Russian and Chinese**, ready to play.

Many people can read a foreign language well enough, but a big campaign or a story-heavy map is more fun to read in your own. Chinese players get English and Russian maps in Chinese, Russian speakers get Chinese and English maps in Russian, and so on. Each map's original creator is credited.

## Maps

<!-- maps -->
| Map | Type | Version | Author | English | Русский | 中文 |
|---|---|---|---|---|---|---|
| [Chronicles of Wandering Swordsman (萍踪侠影录)](maps/wandering-swordsman/) | Campaign (4) | SoD | 大耳老师 (unconfirmed) | [✔](maps/wandering-swordsman/en/) | [✔](maps/wandering-swordsman/ru/) | original (not hosted) |
<!-- /maps -->

Ready-made zips are in [Releases](../../releases).

## How to play
1. Download the `.h3c` (campaign) or `.h3m` (single map) in your language.
2. Copy it into the game's `Maps` folder.
3. Campaign: **New Game → Campaign → Custom Campaign**. Single map: **New Game → Single Scenario**.

You need *Shadow of Death* or later (Complete, HD Edition, Horn of the Abyss). The game shows text in its own code page:
- English maps are plain ASCII and work on any install.
- Russian maps need a Russian (CP1251) install.
- Chinese maps need a Chinese (GBK) install.

## Requests and fixes
- **Want a map translated?** Open an issue with a link and the languages you want.
- **Bad line or typo?** Every map folder has `strings.<lang>.json` (original line → translation), so a fix is a one-line edit. Issues and PRs are welcome.

## Credits and rights
Every map belongs to its creator. These are unofficial, non-commercial fan translations: only the text is changed, and creators are credited on each map page. Originals are hosted only when the creator allows it. **Map authors:** if you want a translation credited differently or removed, open an issue and it will be done.

## The tool
[`tools/h3c_tr.py`](tools/h3c_tr.py) (Python 3, no dependencies) replaces the text in `.h3c` campaigns and `.h3m` maps. Every other byte stays the same.

### Add a map
```sh
mkdir -p maps/<slug> && cd maps/<slug>      # put the original files somewhere outside the repo, e.g. ../../originals/<slug>/
python3 ../../tools/h3c_tr.py scan    ORIG/*.h3m --src en -v        # preview what will be picked up
python3 ../../tools/h3c_tr.py extract ORIG/*.h3m --src en --lang ru # creates strings.ru.json, values empty
# translate the values in strings.ru.json (leave anything that is not real text empty)
python3 ../../tools/h3c_tr.py build   ORIG/*.h3m --src en --lang ru # writes ru/*.h3m
python3 ../../tools/h3c_tr.py check   ORIG/*.h3m --src en --lang ru # proves only the text changed
```
Then add a `map.json` (title, type, `format` such as `SoD` or `HotA`, `source` language, author) and run `python3 tools/h3c_tr.py status --readme README.md` to refresh the table above.

Translation files are keyed by the original line. A new target language is just another `strings.<lang>.json`, and you can translate from whichever existing translation you read best.

### Add a language
Add one line to `LANGS` in `tools/h3c_tr.py`: the code, its name, the game's code page for that language, and the letters of its script. Already there: `en de fr es it pt pl cs hu ru uk bg zh zh-TW ja ko`.

### How it works
- A `.h3c` is several gzip blocks joined together: the campaign header, then one `.h3m` per scenario.
- Every text field is stored as a `uint32` length followed by the bytes, and the game reads the file straight through with no offset tables. So a string can be replaced with one of any length, as long as its length prefix is updated.
- Text is found by heuristic: a plausible length prefix whose bytes decode in the source language's code page and read like text in its script. Resource names (`*.def` sprites, embedded `*.h3m` names) are never touched.
- For alphabetic sources, random bytes can occasionally pass for a short word. `extract` only collects candidates, untranslated entries are left as they are, and `check` lists any short or odd source string that got a translation.
- Tested on 492 maps and campaigns (RoE, SoD, HotA), including the same original campaigns in English and Russian editions.
- Keep the game's markup when translating: `{...}` is yellow highlight, and `@...@` tags must stay.

`tools/merge.py`, `show.py` and `fixjson.py` are helpers for translating in numbered batches. `build` doesn't need them.

---

## Русский

Карты и кампании **Heroes of Might and Magic III**, переведённые между **английским, русским и китайским**: скачал и играешь.

Даже если вы неплохо знаете английский, большую кампанию или карту с длинными текстами приятнее читать на родном языке. Здесь китайские и английские карты на русском, русские и английские на китайском, и так далее. Авторы оригиналов указаны на странице каждой карты.

**Как играть:** скопируйте `.h3c` (кампания) или `.h3m` (одиночная карта) в папку `Maps` игры.
- Кампания: **Новая игра → Кампания → Пользовательская кампания**.
- Одиночная карта: **Новая игра → Одиночный сценарий**.

Для русских карт нужна русская версия игры (CP1251).

Хотите перевод карты или нашли опечатку? Создайте issue.

## 中文

**英雄无敌3** 地图与战役的 **中文、英文、俄文** 互译合集，下载即玩。

很多优秀的地图因为语言障碍而鲜为人知。在这里，中国玩家可以玩到翻译成中文的英文和俄文地图，其他玩家也能用母语游玩中国作者的作品。每张地图都注明原作者。

**游玩方法：** 将 `.h3c`（战役）或 `.h3m`（单人地图）复制到游戏的 `Maps` 文件夹。
- 战役：新游戏 → 战役 → 自定义战役。
- 单人地图：新游戏 → 单人剧本。

中文地图需要中文版游戏（GBK）。

想翻译某张地图，或发现错误？欢迎提交 issue。原作者如希望更改署名或删除译本，请提交 issue，我们会立即处理。
