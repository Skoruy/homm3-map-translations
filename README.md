# HoMM3 Map Translations

**English** · [Русский](#русский) · [中文](#中文)

A hub of **Heroes of Might and Magic III** maps and campaigns translated between **English, Russian and Chinese**, ready to play.

Many people can read a foreign language well enough, but a big campaign or a story-heavy map is more fun to read in your own. Chinese players get English and Russian maps in Chinese, Russian speakers get Chinese and English maps in Russian, and so on. Every map is kept in its original language too, so the hub is a full library: each map in every language it exists in, with its creator credited.

## Maps

<!-- maps -->
| Map | Type | Version | Author | English | Русский | 中文 |
|---|---|---|---|---|---|---|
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
- **Want a map translated?** Open an issue with a link and the languages you want, or translate it yourself with AI (below).
- **Bad line or typo?** Every map folder has `strings.<lang>.json` (original line → translation), so a fix is a one-line edit. Issues and PRs are welcome.

## Translate a new map with AI
Give this prompt to an AI coding agent that can run commands and use GitHub (Claude Code, Codex, Cursor and the like). Fill in the first three lines.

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

## Credits and rights
Every map belongs to its creator. This is an unofficial, non-commercial fan library: originals are stored unchanged, translations change only the text, and creators are credited on each map page. **Map authors:** if you want your map credited differently or removed, open an issue and it will be done.

## The tool
[`tools/h3c_tr.py`](tools/h3c_tr.py) (Python 3, no dependencies) replaces the text in `.h3c` campaigns and `.h3m` maps and leaves every other byte as it was. The full workflow, the rules for translators and how the tool works are in [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Русский

Карты и кампании **Heroes of Might and Magic III**, переведённые между **английским, русским и китайским**: скачал и играешь.

Даже если вы неплохо знаете английский, большую кампанию или карту с длинными текстами приятнее читать на родном языке. Здесь китайские и английские карты на русском, русские и английские на китайском, и так далее. Оригинал каждой карты тоже хранится здесь, так что это полноценная библиотека. Авторы указаны на странице каждой карты.

**Как играть:** скопируйте `.h3c` (кампания) или `.h3m` (одиночная карта) в папку `Maps` игры.
- Кампания: **Новая игра → Кампания → Пользовательская кампания**.
- Одиночная карта: **Новая игра → Одиночный сценарий**.

Для русских карт нужна русская версия игры (CP1251).

Хотите перевод карты или нашли опечатку? Создайте issue. Можно перевести карту и самому, с помощью ИИ: готовый промт в разделе [Translate a new map with AI](#translate-a-new-map-with-ai). Авторы карт: если хотите изменить подпись или убрать карту, создайте issue, и это будет сделано.

## 中文

**英雄无敌3** 地图与战役的 **中文、英文、俄文** 互译合集，下载即玩。

很多优秀的地图因为语言障碍而鲜为人知。在这里，中国玩家可以玩到翻译成中文的英文和俄文地图，其他玩家也能用母语游玩中国作者的作品。每张地图的原版也一并收录，并注明原作者。

**游玩方法：** 将 `.h3c`（战役）或 `.h3m`（单人地图）复制到游戏的 `Maps` 文件夹。
- 战役：新游戏 → 战役 → 自定义战役。
- 单人地图：新游戏 → 单人剧本。

中文地图需要中文版游戏（GBK）。

想翻译某张地图，或发现错误？欢迎提交 issue。也可以用 AI 自己翻译，提示词见 [Translate a new map with AI](#translate-a-new-map-with-ai)。原作者如希望更改署名或删除地图，请提交 issue，我们会立即处理。
