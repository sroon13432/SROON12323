#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 2nd batch (JA) images, 1200x675."""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_R = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = HERE
W, H = 1200, 675


def f(size):
    return ImageFont.truetype(FONT_R, size)


def tw(draw, s, font, stroke=0):
    b = draw.textbbox((0, 0), s, font=font, stroke_width=stroke)
    return b[2] - b[0]


def wrap(draw, s, font, maxw, stroke=0):
    tokens = []
    for wd in s.split(" "):
        if tw(draw, wd, font, stroke) <= maxw:
            tokens.append(wd)
        else:
            buf = ""
            for ch in wd:
                if tw(draw, buf + ch, font, stroke) <= maxw:
                    buf += ch
                else:
                    if buf:
                        tokens.append(buf)
                    buf = ch
            if buf:
                tokens.append(buf)
    lines, cur = [], ""
    for tk in tokens:
        t = (cur + " " + tk) if cur else tk
        if tw(draw, t, font, stroke) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = tk
    if cur:
        lines.append(cur)
    return lines


def grad(bg_from, bg_to):
    im = Image.new("RGB", (W, H), bg_from)
    d = ImageDraw.Draw(im)
    c1 = tuple(int(bg_from[i:i + 2], 16) for i in (1, 3, 5))
    c2 = tuple(int(bg_to[i:i + 2], 16) for i in (1, 3, 5))
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return im


def chip(d, x, y, text, size=20, pad=18, fill="#1f2a3c", fg="#e6eefc", border=None):
    font = f(size)
    w = tw(d, text, font, 1) + pad * 2
    h = size + pad * 1.2
    d.rounded_rectangle([x, y, x + w, y + h], radius=h / 2, fill=fill, outline=border, width=2)
    d.text((x + pad, y + h / 2), text, font=font, fill=fg, anchor="lm", stroke_width=1, stroke_fill=fg)
    return w


# ------------------------------------------------ 1. monitor comparison hero
def monitor(d, x0, y0, w, h, frame, screen, accent, label):
    """Draw a monitor: screen + stand + in-screen refresh label."""
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=12, fill=frame)
    d.rectangle([x0 + 9, y0 + 9, x0 + w - 9, y0 + h - 12], fill=screen)
    d.text((x0 + w / 2, y0 + h / 2 - 6), label, font=f(46), fill=accent, anchor="mm",
           stroke_width=1, stroke_fill=accent)
    d.rectangle([x0 + 30, y0 + h - 34, x0 + w - 30, y0 + h - 26], fill=accent)
    cx = x0 + w // 2
    d.rectangle([cx - 11, y0 + h, cx + 11, y0 + h + 26], fill=frame)
    d.rounded_rectangle([cx - 58, y0 + h + 26, cx + 58, y0 + h + 38], radius=6, fill=frame)


def img_monitor():
    im = grad("#070c16", "#101c2e")
    d = ImageDraw.Draw(im)
    A = "#33e1a1"   # ZOWIE accent
    B = "#5aa9ff"   # Alienware accent
    d.ellipse([880, -200, 1420, 340], fill="#0d1b2c")

    chip(d, 60, 48, "24.5インチ / FPS向け / 1対1比較", size=19, fill="#0d1b2c", fg="#9fb6cf", border="#25405c")
    d.text((58, 96), "XL2546X  vs  AW2523HF", font=f(52), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
    d.text((60, 164), "DyAc 2の240Hz TN と 360Hz Fast IPS、どっちを選ぶ？", font=f(25), fill="#93a8bf")

    # left card
    d.rounded_rectangle([58, 214, 588, 600], radius=20, fill="#0a1626", outline="#1d3b58", width=2)
    monitor(d, 178, 232, 290, 132, "#16283c", "#080d14", A, "240Hz")
    d.text((92, 414), "BenQ ZOWIE", font=f(24), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
    d.text((92, 444), "XL2546X", font=f(32), fill=A, stroke_width=1, stroke_fill=A)
    rows_l = [("Fast TN", "パネル"), ("DyAc 2", "残像低減")]
    y = 492
    for k, v in rows_l:
        d.text((92, y), k, font=f(20), fill="#dbe9f7")
        d.text((250, y + 3), v, font=f(16), fill="#7f96ad")
        y += 26
    d.text((92, 548), "99,000円前後", font=f(21), fill=A, stroke_width=1, stroke_fill=A)
    d.text((286, 551), "在庫限り", font=f(16), fill="#7f96ad")

    # right card
    d.rounded_rectangle([612, 214, 1142, 600], radius=20, fill="#0a1626", outline="#1d3b58", width=2)
    monitor(d, 732, 232, 290, 132, "#1b2433", "#080d14", B, "360Hz")
    d.text((646, 414), "Dell Alienware", font=f(24), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
    d.text((646, 444), "AW2523HF", font=f(32), fill=B, stroke_width=1, stroke_fill=B)
    rows_r = [("Fast IPS", "パネル"), ("sRGB 99%", "色域")]
    y = 492
    for k, v in rows_r:
        d.text((646, y), k, font=f(20), fill="#dbe9f7")
        d.text((812, y + 3), v, font=f(16), fill="#7f96ad")
        y += 26
    d.text((646, 548), "中古37,000円", font=f(21), fill=B, stroke_width=1, stroke_fill=B)
    d.text((818, 551), "新品は終了", font=f(16), fill="#7f96ad")

    # VS badge
    d.ellipse([566, 348, 634, 416], fill="#122238", outline="#2b4a68", width=2)
    d.text((600, 382), "VS", font=f(26), fill="#ffffff", anchor="mm", stroke_width=1, stroke_fill="#ffffff")

    d.rectangle([0, 616, W, H], fill="#060b14")
    d.text((60, 636), "funwithst.blogspot.com", font=f(20), fill="#5f7d9b")
    d.text((1140, 636), "2026.12 実売価格つき比較", font=f(20), fill="#7f96ad", anchor="ra")
    im.save(os.path.join(OUT, "zowie-vs-alienware-hero.png"))


# ------------------------------------------------------- 2. RESCENE hero
def img_nomics_hero():
    im = grad("#2a0722", "#4a0f3c")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    G = "#f4c95d"
    for r, a in ((520, "#3a0b30"), (390, "#4a0e3a"), (280, "#5c1449")):
        d.ellipse([1140 - r, 20 - r // 2, 1140 + r, 20 + r // 2], fill=a)

    chip(d, 68, 54, "韓国エコノミスト 2026.12.6 報道", size=19, fill="#3a0f2e", fg="#ffb3d2", border="#62194a")
    d.text((66, 108), "リセンヌノミクス", font=f(46), fill="#ffd9e8", stroke_width=1, stroke_fill="#ffd9e8")
    d.text((64, 168), "15億", font=f(120), fill=G, stroke_width=2, stroke_fill=G)
    d.text((408, 232), "ウォン", font=f(46), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
    d.text((64, 316), "年間広告費がこの水準を突破", font=f(38), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
    d.rectangle([66, 380, 620, 384], fill=P)
    d.text((66, 404), "企業が広告モデルの順番待ちに番号札を取る", font=f(24), fill="#f0c3d6")
    d.text((66, 444), "デビューから2年9か月で、流通業界の「基準線」に", font=f(24), fill="#f0c3d6")

    # right: three stat cards
    stats = [("CU コラボパン", "470万個", "最短期間の最多販売記録"),
             ("CU コラボ弁当", "100万個", "1か月未満・売上約60億ウォン"),
             ("広告ブランド評判", "全体1位", "816万点・肯定比率95.63%")]
    y = 112
    for title, big, sub in stats:
        d.rounded_rectangle([760, y, 1146, y + 140], radius=16, fill="#3a0f2e", outline="#66204e", width=2)
        d.text((784, y + 12), title, font=f(19), fill="#ffb3d2")
        d.text((784, y + 40), big, font=f(40), fill=G, stroke_width=1, stroke_fill=G)
        d.text((784, y + 100), sub, font=f(17), fill="#e8c9d8")
        y += 156

    d.rectangle([0, 600, W, H], fill="#1e0618")
    d.text((66, 620), "funwithst.blogspot.com  /  RESCENE 広告価値レポート", font=f(20), fill="#c08aa4")
    im.save(os.path.join(OUT, "rescene-nomics-hero.png"))


# --------------------------------------------- 3. RESCENE brand infographic
def img_nomics_brands():
    im = grad("#120d1c", "#221330")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    G = "#f4c95d"
    chip(d, 60, 44, "RESCENE / ブランド協業マップ", size=19, fill="#261534", fg=P, border="#4a2a5e")
    d.text((58, 90), "業種をまたいで名前が置かれている", font=f(38), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")

    brands = [
        ("コンビニ", "CU", "パン470万個・弁当100万個"),
        ("化粧品", "ハンスキン", "7日で11万個"),
        ("金融", "ウリ銀行", "積金キャンペーン"),
        ("モビリティ", "TMAP", "レミニ 3Dアイコン"),
        ("カフェ", "ハリス", "限定MD 3種"),
        ("保険", "農協損保", "動画202万回"),
    ]
    x0, y0 = 60, 156
    for i, (cat, name, note) in enumerate(brands):
        cx = x0 + (i % 2) * 396
        cy = y0 + (i // 2) * 128
        d.rounded_rectangle([cx, cy, cx + 372, cy + 112], radius=14, fill="#261534", outline="#43285a", width=2)
        d.text((cx + 20, cy + 12), cat, font=f(18), fill=P)
        d.text((cx + 20, cy + 38), name, font=f(30), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
        d.text((cx + 20, cy + 80), note, font=f(19), fill="#c9b4d8")

    # right column: numbers
    d.rounded_rectangle([886, 156, 1140, 540], radius=18, fill="#2a1436", outline="#4d2b60", width=2)
    d.text((910, 174), "数字で見る", font=f(24), fill=G)
    items = [("年間広告費", "15億ウォン"), ("基準線の広告契約", "年数億〜数十億"), ("肯定比率", "95.63%"), ("デビュー", "2024年3月")]
    y = 214
    for k, v in items:
        d.text((910, y), k, font=f(18), fill="#b9a4ca")
        d.text((910, y + 24), v, font=f(26), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
        y += 78

    d.rectangle([0, 566, W, H], fill="#0f0a17")
    d.text((58, 590), "広告費は「認知・購買・コンテンツ・リスク回避」の4層に払われている", font=f(21), fill="#cbb8d9")
    d.text((58, 626), "出典: 韓国エコノミスト 2026.12.6 / 各社発表・報道", font=f(17), fill="#7c6a8c")
    im.save(os.path.join(OUT, "rescene-nomics-brands.png"))


# ---------------------------------------------------- 4. RESCENE bond story
def img_bond_story():
    im = grad("#1a0a1e", "#2c1026")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    chip(d, 60, 44, "YTN 2026.12.7 11:42 報道 / ウォニのYouTube", size=18, fill="#2a1430", fg="#ffb3d2", border="#4f2352")
    d.text((58, 92), "「寝なくてもいい」", font=f(58), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
    d.text((60, 164), "深夜の練習室まで迎えに来たミナミ", font=f(28), fill=P)

    steps = [
        ("1", "音楽番組でダンスの振り付けをミス"),
        ("2", "ウォニは1人で会社の練習室へ。深夜まで振り合わせ"),
        ("3", "ミナミは宿舎に姿がないことに気づき、代表に電話"),
        ("4", "寝る準備をしていたが「1人では変わらない」と練習室へ"),
        ("5", "「寝なくてもいいから」— ウォニは涙"),
    ]
    y = 224
    d.rectangle([84, y + 20, 88, y + 42 + (len(steps) - 1) * 78], fill="#4a2a52")
    for num, text in steps:
        d.ellipse([78, y + 12, 94, y + 28], fill=P)
        d.text((112, y), text, font=f(23), fill="#ffffff", stroke_width=1, stroke_fill="#ffffff")
        y += 78

    d.rounded_rectangle([772, 210, 1150, 596], radius=18, fill="#2a1430", outline="#4d2350", width=2)
    d.text((796, 230), "この話が強かった理由", font=f(23), fill="#ffb3d2")
    bullets = [
        "失敗を隠さず、自分から話した",
        "「頑張ります」ではなく、深夜に実際へ向かった",
        "時刻と行動が具体的で、ファン以外にも伝わる",
        "商品開発・旅番組と同じ人物像の延長にある",
    ]
    yy = 280
    for b in bullets:
        d.ellipse([798, yy + 10, 808, yy + 20], fill=P)
        for ln in wrap(d, b, f(19), 300):
            d.text((820, yy), ln, font=f(19), fill="#e2c8d8")
            yy += 30
        yy += 22

    d.rectangle([0, 600, W, H], fill="#150818")
    d.text((58, 620), "funwithst.blogspot.com  /  RESCENE メンバーストーリー", font=f(20), fill="#a8789a")
    im.save(os.path.join(OUT, "rescene-bond-story.png"))


if __name__ == "__main__":
    img_monitor()
    img_nomics_hero()
    img_nomics_brands()
    img_bond_story()
    for n in ("zowie-vs-alienware-hero.png", "rescene-nomics-hero.png",
              "rescene-nomics-brands.png", "rescene-bond-story.png"):
        p = os.path.join(OUT, n)
        print(n, os.path.getsize(p), Image.open(p).size)
