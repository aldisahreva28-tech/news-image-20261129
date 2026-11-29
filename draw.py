#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Authored from scratch in this session. Uses Pillow + DejaVu/Liberation fonts.
All six stories were first reported on Sunday 29 November 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (110, 110, 110)
LIGHT = (238, 238, 232)
RULE = (150, 150, 150)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill=INK, spacing=4):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def main():
    img = Image.new("RGB", (W, H), (255, 253, 247))
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN
    y = 26

    # ---- top dateline bar ----
    f_small = font(SANS_B, 17)
    d.text((x0, y), "SUNDAY, 29 NOVEMBER 2026", font=f_small, fill=INK)
    tag = "WORLD EDITION  •  SIX STORIES, ONE PAGE"
    d.text((x1 - d.textlength(tag, font=f_small), y), tag, font=f_small, fill=RED)
    y += 30
    d.line([(x0, y), (x1, y)], fill=INK, width=3)
    y += 14

    # ---- masthead (auto-fit so it never clips) ----
    title = "THE WORLD TODAY"
    mast_size = 96
    while mast_size > 40:
        f_mast = font(SERIF_B, mast_size)
        if d.textlength(title, font=f_mast) <= x1 - x0:
            break
        mast_size -= 2
    d.text(((W - d.textlength(title, font=f_mast)) / 2, y), title,
           font=f_mast, fill=INK)
    y += mast_size + 16
    f_sub = font(SANS, 19)
    sub = "The day's world news, summed up in a single page"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, y), sub,
           font=f_sub, fill=GREY)
    y += 30
    d.line([(x0, y), (x1, y)], fill=INK, width=2)
    y += 16

    # ---- LEAD STORY: Spain election (full width) ----
    f_kick = font(SANS_B, 20)
    d.text((x0, y), "SPAIN DECIDES", font=f_kick, fill=RED)
    y += 30
    f_lead = font(SERIF_B, 46)
    y = draw_wrapped(
        d, "Spain votes in snap election as far right eyes power",
        f_lead, x0, y, x1 - x0, spacing=2)
    y += 4
    f_body = font(SERIF, 22)
    y = draw_wrapped(
        d,
        "More than 38.6 million Spaniards go to the polls today to elect "
        "350 members of Congress. Final surveys put the centre-right "
        "People's Party ahead, with Vox close behind \u2014 a PP\u2013Vox "
        "majority would bring the far right into national government for "
        "the first time since Franco.",
        f_body, x0, y, x1 - x0, spacing=3)
    y += 8
    # small flag-colour accent strip under the lead story
    d.rectangle([x0, y, x1, y + 10], fill=(170, 21, 27))
    d.rectangle([x0, y + 10, x1, y + 20], fill=(241, 191, 0))
    y += 28
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 12

    # ---- 2x2 grid: stories 2-5 ----
    col_w = (x1 - x0 - 28) // 2
    grid_top = y
    stories = [
        ("CALIFORNIA", "5.0 quake rattles Los Angeles",
         "A magnitude 5.0 earthquake struck off the California coast "
         "overnight, shaking homes across Los Angeles. Tremors were felt "
         "across the region; no major damage was immediately reported."),
        ("ISRAEL", "Netanyahu offers rival first turn as PM",
         "In unity-government talks, Prime Minister Netanyahu is reported "
         "willing to let former military chief Gadi Eisenkot serve first "
         "as prime minister under a rotation deal."),
        ("TAIWAN", "KMT sweeps local polls; nuclear vote passes",
         "The opposition KMT won 11 of 22 mayor and county posts in "
         "Taiwan's local elections, while voters backed restarting "
         "nuclear power in a referendum, 62% to 38%."),
        ("RIYADH", "Saudi intercepts Houthi missiles",
         "Saudi defences intercepted missiles as Yemen's Houthis claimed "
         "attacks on Riyadh airport and energy sites, the latest "
         "escalation in the region's shadow war."),
    ]
    f_k = font(SANS_B, 17)
    f_h = font(SERIF_B, 27)
    f_b = font(SERIF, 19)
    cell_h = 170
    for i, (kick, head, body) in enumerate(stories):
        cx = x0 + (i % 2) * (col_w + 28)
        cy = grid_top + (i // 2) * (cell_h + 14)
        d.text((cx, cy), kick, font=f_k, fill=RED)
        hy = draw_wrapped(d, head, f_h, cx, cy + 26, col_w, spacing=1)
        draw_wrapped(d, body, f_b, cx, hy + 4, col_w, spacing=2)
        if i % 2 == 0:
            d.line([(cx + col_w + 14, cy), (cx + col_w + 14, cy + cell_h - 8)],
                   fill=RULE, width=1)
    y = grid_top + 2 * cell_h + 14
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 16

    # ---- bottom band: story 6, Afghanistan ----
    d.text((x0, y), "AFGHANISTAN", font=f_k, fill=RED)
    y += 26
    y = draw_wrapped(d, "School blast in Kunar kills 10, wounds 110",
                     f_h, x0, y, x1 - x0, spacing=1)
    y = draw_wrapped(
        d,
        "An explosion at a mining-explosives depot beside a school in "
        "Asadabad, Kunar, killed 10 people and wounded 110, most of them "
        "children, officials said.",
        f_b, x0, y + 4, x1 - x0, spacing=2)
    y += 10

    # ---- footer ----
    d.line([(x0, y), (x1, y)], fill=INK, width=2)
    y += 10
    f_f = font(SANS, 16)
    foot = ("Sources: Reuters  •  BBC  •  The Hindu  •  India Today  •  "
            "Newsmriti round-up  •  All stories first reported 29 Nov 2026")
    d.text((x0, y), foot, font=f_f, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
