# Sum Up 29 November 2026 World News in One Image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/aldisahreva28-tech/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/aldisahreva28-tech/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A single-page newspaper front page — **"The World Today"** — summing up
Sunday 29 November 2026 in six stories, all first reported that day:

1. **Spain votes in snap election as far right eyes power** — more than
   38.6 million Spaniards elect 350 members of Congress; a PP–Vox majority
   would bring the far right into national government for the first time
   since Franco. *(Reuters)*
2. **5.0 quake rattles Los Angeles** — a magnitude 5.0 earthquake off the
   California coast shook homes across the Los Angeles region overnight.
   *(The Hindu / India Today)*
3. **Netanyahu offers rival first turn as PM** — unity-government talks
   reportedly include letting former military chief Gadi Eisenkot serve
   first as prime minister in a rotation deal. *(BBC)*
4. **KMT sweeps local polls; nuclear vote passes** — Taiwan's opposition
   KMT won 11 of 22 mayor and county posts, and voters backed restarting
   nuclear power, 62% to 38%. *(29 Nov morning round-up)*
5. **Saudi intercepts Houthi missiles** — Saudi defences intercepted
   missiles as Yemen's Houthis claimed attacks on Riyadh airport and
   energy sites. *(The Hindu)*
6. **School blast in Kunar kills 10, wounds 110** — an explosion at a
   mining-explosives depot beside a school in Asadabad, Afghanistan, killed
   10 and wounded 110, most of them children. *(The Hindu)*

## How it works

`entry.png` is a 1024×1024 PNG front page drawn with Pillow by `draw.py`
(DejaVu Serif/Sans fonts): a masthead, a lead story on the Spain election,
a two-by-two grid of four stories, and a closing story on the Kunar blast.

`main.py` (standard library only, no network) copies `entry.png` from the
repository root into `$MAKEFUN_OUTPUT_DIR/entry.png`, creating the output
directory if needed.

## Reproduce

```sh
python3 draw.py        # regenerate entry.png (byte-identical)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
