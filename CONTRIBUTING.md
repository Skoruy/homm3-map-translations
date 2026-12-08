# Adding a map or a translation

This is the full workflow. It is written so that a person or an AI agent can follow it from start to pull request.

## Layout
```
maps/<slug>/
  map.json              title, type, format, source language, author
  README.md             story, chapter list, download links, credits
  <src>/                the original files, unchanged (e.g. zh/, en/, ru/)
  <lang>/               a translated copy per language
  strings.<lang>.json   original line → translation, one file per target language
  glossary.<lang>.md    how names and terms are spelled in that language
```
`<slug>` is a short lowercase name, e.g. `wandering-swordsman`. Language codes are the keys of `LANGS` in `tools/h3c_tr.py` (`en ru zh` and others).

## Steps
Run everything from `maps/<slug>/`. `<src>` is the original's language, `<lang>` the target.

1. **Add the original.** Put the `.h3m` or `.h3c` files, unchanged, in `maps/<slug>/<src>/`.
2. **Preview** what will be picked up as text:
   ```sh
   python3 ../../tools/h3c_tr.py scan <src>/* --src <src> -v
   ```
3. **Extract** the lines. This creates `strings.<lang>.json` with every value empty and keeps any translations already in it:
   ```sh
   python3 ../../tools/h3c_tr.py extract <src>/* --src <src> --lang <lang>
   ```
4. **Translate** the values in `strings.<lang>.json`. Rules:
   - Leave a value empty if the key is not real text (a stray byte sequence, a file name). Empty values keep the original.
   - Keep the game's markup: `{...}` is yellow highlight, `@...@` tags stay as they are, and keep line breaks.
   - Use the official HoMM3 names of creatures, artifacts, spells and skills in the target language.
   - Spell character and place names the same way everywhere and write them down in `glossary.<lang>.md`.
   - The target language must fit its game code page: English in ASCII, Russian in CP1251, Chinese in GBK. Avoid fancy quotes and dashes outside those.
   - For big maps, work in numbered batches: `tools/show.py` prints keys by index from `order.json`, `tools/merge.py` merges batch files into `strings.<lang>.json`, and `tools/fixjson.py` repairs unescaped quotes in batch files.
   - You can translate from an existing translation (e.g. from `strings.en.json` into a new language) if you read that one better: the keys are always the original lines.
5. **Build** the translated files into `<lang>/`:
   ```sh
   python3 ../../tools/h3c_tr.py build <src>/* --src <src> --lang <lang>
   ```
   The output keeps the original file names. Rename them into the target language (for example, the difficulty in a campaign's name).
6. **Check** that only the text changed. It must report `ok` for every part. Look over anything it lists as suspicious:
   ```sh
   python3 ../../tools/h3c_tr.py check <src>/* --src <src> --lang <lang>
   ```
7. **Describe the map.** Add `map.json`:
   ```json
   {
    "title": "English title",
    "original_title": "title in the original language, if different",
    "type": "Campaign (4)",
    "source": "zh",
    "author": "the map's creator",
    "format": "SoD"
   }
   ```
   `type` is `Campaign (N)` with the number of scenarios, or `Single map (S/M/L/XL)`. `format` is the game version the map needs: `RoE`, `AB`, `SoD`, `HotA` and so on. Then write `README.md`, using `maps/wandering-swordsman/README.md` as the model: a short story summary, the download folders, tips, and credits (author, where the files came from, how it was translated).
8. **Update the table** in the main README:
   ```sh
   python3 tools/h3c_tr.py status --readme README.md
   ```
9. **Open a pull request** with the title `Add <map title> (<languages>)`. In the description, say where the original came from, who made it, and how it was translated (by hand, machine-assisted, checked by whom).

## Credits and originals
Always credit the map's creator in `map.json` and the map's README. If the author is unknown or unsure, say so. Originals are stored unchanged next to the translations. If an author asks for a change or a removal, it is done.

## Adding a language
Add one line to `LANGS` in `tools/h3c_tr.py`: the code, its name, the game's code page for that language, and the letters of its script. Already there: `en de fr es it pt pl cs hu ru uk bg zh zh-TW ja ko`.

## How the tool works
`tools/h3c_tr.py` (Python 3, no dependencies) changes only the text in `.h3c` campaigns and `.h3m` maps. Every other byte stays the same.
- A `.h3c` is several gzip blocks joined together: the campaign header, then one `.h3m` per scenario.
- Every text field is stored as a `uint32` length followed by the bytes, and the game reads the file straight through with no offset tables. So a string can be replaced with one of any length, as long as its length prefix is updated.
- Text is found by heuristic: a plausible length prefix whose bytes decode in the source language's code page and read like text in its script. Resource names (`*.def` sprites, embedded `*.h3m` names) are never touched.
- For alphabetic sources, random bytes can occasionally pass for a short word. `extract` only collects candidates, untranslated entries are left as they are, and `check` lists any short or odd source string that got a translation.
- Tested on 492 maps and campaigns (RoE, SoD, HotA), including the same original campaigns in English and Russian editions.
