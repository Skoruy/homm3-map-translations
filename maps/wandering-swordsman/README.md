# Chronicles of Wandering Swordsman (萍踪侠影录)

A four-chapter HoMM3 campaign based on Liang Yusheng's wuxia novel *Pingzong Xiaying Lu* (萍踪侠影录, 1959). Set in the Ming dynasty at the time of the Oirat wars, it follows Yun Lei, granddaughter of a wrongly executed envoy, and Zhang Danfeng, son of her family's sworn enemy.

1. Death at Yanmen
2. Flower-Scattering Heroine
3. Blackstone Manor
4. The Greenwood Arrow

## Download
- Chinese (original): [`zh/`](zh/) (简单, 普通, 困难, 不可能)
- English: [`en/`](en/) (Easy, Normal, Hard, Impossible)
- Russian: [`ru/`](ru/) (Легкая, Средняя, Сложная, Невозможная)

Copy one `.h3c` into your `Maps` folder, then choose **New Game → Campaign → Custom Campaign**. Requires *Shadow of Death* or later, in a version that matches the language (Chinese GBK, Russian CP1251; English works anywhere).

Tips: the campaign is hard, and its in-game hints (shown in yellow) matter. Some carry-over choices can make later chapters unwinnable, so read the hints before you finish each chapter.

## Credits
- Original campaign by a Chinese author, probably **大耳老师**. This is not confirmed: if you know the author, please open an issue.
- The source files came from a YouTube uploader's shared archive. They are stored unchanged in `zh/`.
- Translation: machine-assisted (Claude), with English names in pinyin and official English HoMM3 names for artifacts and spells. Spellings of names and terms are in `glossary.en.md` / `glossary.ru.md`.

## Files
- `strings.en.json`, `strings.ru.json`: Chinese → translation for every string. Edit these to fix wording.
- `order.json`, `batches/`: working files from translating in batches.
