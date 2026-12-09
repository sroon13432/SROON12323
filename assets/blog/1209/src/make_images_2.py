#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 2차 2편 이미지 (1200x675)."""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_R = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1200, 675


def f(size):
    return ImageFont.truetype(FONT_R, size)


def tw(draw, s, font, stroke=0):
    b = draw.textbbox((0, 0), s, font=font, stroke_width=stroke)
    return b[2] - b[0]


def wrap(draw, s, font, maxw, stroke=0):
    lines, cur = [], ""
    for ch in s:
        t = cur + ch
        if tw(draw, t, font, stroke) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, size, fill, stroke=1, anchor=None):
    font = f(size)
    draw.text((x, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=fill, anchor=anchor)


def grad(bg_from, bg_to):
    im = Image.new("RGB", (W, H), bg_from)
    d = ImageDraw.Draw(im)
    c1 = tuple(int(bg_from[i:i + 2], 16) for i in (1, 3, 5))
    c2 = tuple(int(bg_to[i:i + 2], 16) for i in (1, 3, 5))
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return im


def chip(d, x, y, s, size=19, pad=16, fill="#16243a", fg="#8fd3ff", border="#2a4a6e"):
    font = f(size)
    w = tw(d, s, font, 1) + pad * 2
    h = size + pad * 1.15
    d.rounded_rectangle([x, y, x + w, y + h], radius=h / 2, fill=fill, outline=border, width=2)
    d.text((x + pad, y + h / 2), s, font=font, fill=fg, anchor="lm", stroke_width=1, stroke_fill=fg)
    return w


# ------------------------------------------------------------------ 1. Quest hero
def img_quest_hero():
    im = grad("#08121f", "#122a44")
    d = ImageDraw.Draw(im)
    C = "#5fd0ff"
    G = "#ffd166"
    d.ellipse([880, -180, 1320, 260], fill="#102537")
    d.ellipse([960, -100, 1240, 180], outline=C, width=3)
    chip(d, 70, 54, "VRヘッドセット / 公式価格 2026年12月", fg=C)
    text(d, 68, 104, "Meta Quest 3", 52, "#ffffff")
    text(d, 68, 166, "vs Meta Quest 3S", 52, C)
    text(d, 72, 240, "同じチップ、違う見え方。差はレンズと解像度", 22, "#a9c4dc", 0)

    # price cards
    d.rounded_rectangle([70, 292, 566, 430], radius=16, fill="#0d1e31", outline="#28486a", width=2)
    text(d, 94, 310, "Quest 3  512GB", 24, "#dceaf7", 0)
    text(d, 94, 348, "102,300円", 40, G)
    text(d, 94, 398, "パンケーキ / 25PPD / 110°", 19, "#8fa9c1", 0)

    d.rounded_rectangle([70, 448, 566, 586], radius=16, fill="#0d1e31", outline="#28486a", width=2)
    text(d, 94, 466, "Quest 3S  128GB", 24, "#dceaf7", 0)
    text(d, 94, 504, "59,400円", 40, C)
    text(d, 94, 554, "フレネル / 20PPD / 96°", 19, "#8fa9c1", 0)

    # spec card
    d.rounded_rectangle([606, 100, 1130, 586], radius=18, fill="#0c1b2c", outline="#29496b", width=2)
    text(d, 632, 118, "主な違い", 25, "#ffffff")
    d.line([(632, 156), (1104, 156)], fill="#22405f", width=2)
    rows = [
        ("レンズ", "パンケーキ", "フレネル"),
        ("解像度（片目）", "2064×2208", "1832×1920"),
        ("視野角（水平）", "110度", "96度"),
        ("レンズ間隔", "無段階", "3段階"),
        ("深度センサー", "あり", "なし"),
        ("ストレージ", "512GB", "128/256GB"),
    ]
    text(d, 800, 168, "Quest 3", 19, G, 0)
    text(d, 994, 168, "Quest 3S", 19, C, 0)
    y = 202
    for i, (k, a, b) in enumerate(rows):
        if i % 2 == 0:
            d.rectangle([620, y - 6, 1116, y + 50], fill="#0f2236")
        text(d, 632, y, k, 20, "#9fb6cc", 0)
        text(d, 806, y, a, 21, "#ffffff", 0)
        text(d, 986, y, b, 19, "#c9e6f8", 0)
        y += 58

    d.rectangle([0, 618, W, H], fill="#07111c")
    text(d, 70, 636, "funwithst.blogspot.com", 19, "#5c7c99", 0)
    text(d, 1130, 636, "価格差 42,900円", 20, G, 1, anchor="ra")
    im.save(os.path.join(HERE, "meta-quest-3-3s-hero.png"))


# --------------------------------------------------------------- 2. Quest chooser
def img_quest_choice():
    im = grad("#0a1a12", "#123524")
    d = ImageDraw.Draw(im)
    Y = "#ffd166"
    C = "#7fe3b0"
    d.ellipse([860, -180, 1340, 240], fill="#123a27")
    chip(d, 70, 52, "選び方フローチャート", fg=Y, fill="#14382a", border="#2c5f42")
    text(d, 68, 100, "結局どっちを買う？", 48, "#ffffff")
    text(d, 70, 164, "判断軸はひとつ — VRの中で文字を読む時間が長いか", 22, "#a9d9bd", 0)

    # left panel
    d.rounded_rectangle([70, 214, 566, 560], radius=18, fill="#0e2c1f", outline="#2f6a4b", width=2)
    text(d, 96, 232, "Quest 3S が向く人", 27, C)
    text(d, 96, 270, "59,400円 / 128GB", 30, "#ffffff")
    items = ["初めてのVRで、まず本数を遊びたい", "ゲーム中心で、文字はあまり読まない", "2台目・サブ機として安くそろえたい"]
    y = 322
    for it in items:
        d.ellipse([96, y + 8, 108, y + 20], fill=C)
        for i, ln in enumerate(wrap(d, it, f(21), 420)):
            text(d, 120, y + i * 28, ln, 21, "#dcefe3", 0)
        y += 66
    text(d, 96, 508, "公式価格の差は42,900円（実売で約5万円）", 19, "#8fc6a5", 0)

    # right panel
    d.rounded_rectangle([606, 214, 1130, 560], radius=18, fill="#1d1a10", outline="#6b5a2b", width=2)
    text(d, 632, 232, "Quest 3 が向く人", 27, Y)
    text(d, 632, 270, "102,300円 / 512GB", 30, "#ffffff")
    items = ["ブラウザ・字幕・作業画面の文字を読む", "PCVRやシミュレーターで使う", "家族で共用する（IPD無段階）"]
    y = 322
    for it in items:
        d.ellipse([632, y + 8, 644, y + 20], fill=Y)
        for i, ln in enumerate(wrap(d, it, f(21), 450)):
            text(d, 656, y + i * 28, ln, 21, "#f0e6c8", 0)
        y += 66
    text(d, 632, 508, "25PPD・視野110度・深度センサー", 19, "#c9b072", 0)

    d.rectangle([0, 592, W, H], fill="#08170f")
    text(d, 70, 612, "funwithst.blogspot.com", 19, "#5f8a70", 0)
    text(d, 1130, 612, "2026年12月時点の公式税込価格", 19, "#8fc6a5", 0, anchor="ra")
    im.save(os.path.join(HERE, "meta-quest-3-3s-choice.png"))


# --------------------------------------------------------- 3. Rescene hero
def img_rescene_hero():
    im = grad("#2a0b2b", "#4b1040")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    G = "#f4c95d"
    for r, a in ((520, "#3a1038"), (400, "#4a1442"), (300, "#5c1a4d")):
        d.ellipse([1120 - r, 30 - r // 2, 1120 + r, 30 + r // 2], fill=a)
    text(d, 72, 54, "RESCENE  /  OFFICIAL YOUTUBE", 22, P, 1)
    text(d, 70, 96, "2027 SEASON'S", 46, "#ffffff")
    text(d, 70, 152, "GREETINGS Behind", 52, P)
    text(d, 72, 226, "初のシーズングリーティング撮影の舞台裏", 23, "#f0c3d6", 0)

    stats = [("48万", "回再生"), ("1.9万", "高評価"), ("2,733", "コメント")]
    x = 72
    for i, (num, lab) in enumerate(stats):
        d.rounded_rectangle([x, 292, x + 238, 420], radius=16, fill="#3a1038", outline="#6b2456", width=2)
        text(d, x + 22, 312, num, 50, "#ffffff")
        text(d, x + 22, 378, lab, 21, "#e0a8c4", 0)
        x += 258

    d.rectangle([72, 456, 560, 460], fill=P)
    text(d, 72, 478, "公開 2026年11月16日 20:00", 21, "#f7d4e3", 0)
    text(d, 72, 512, "長さ 22分21秒 / 12月8日時点の公開統計", 21, "#f7d4e3", 0)
    text(d, 72, 556, "初日2万回 → 翌日36万回へ", 25, G)

    # right decorative play card
    d.rounded_rectangle([852, 292, 1130, 560], radius=20, fill="#3a1038", outline="#6b2456", width=2)
    d.ellipse([931, 340, 1051, 460], fill="#ff5fa2")
    d.polygon([(979, 374), (979, 426), (1025, 400)], fill="#2a0b2b")
    text(d, 878, 486, "Behind the shoot", 21, "#f0c3d6", 0)
    text(d, 878, 518, "リブの前髪・チアが話題", 19, "#c9a3b8", 0)

    d.rectangle([0, 600, W, H], fill="#1e0820")
    text(d, 70, 620, "funwithst.blogspot.com  /  RESCENE 2027 SEASON'S GREETINGS 解説", 19, "#8f7086", 0)
    im.save(os.path.join(HERE, "rescene-seasons-greetings-hero.png"))


# --------------------------------------------------------- 4. Rescene views chart
def img_rescene_views():
    im = grad("#140f1f", "#241031")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    data = [("11/16", 2.0), ("11/17", 35.9), ("11/18", 40.8), ("11/19", 42.2), ("11/20", 43.3),
            ("11/21", 44.5), ("11/22", 45.3), ("11/23", 45.8), ("11/24", 46.1), ("11/25", 46.4),
            ("11/26", 46.6), ("11/27", 46.7), ("11/28", 46.9), ("11/29", 47.1), ("11/30", 47.2),
            ("12/01", 47.4), ("12/02", 47.5), ("12/03", 47.6), ("12/04", 47.7), ("12/05", 47.8),
            ("12/06", 47.9), ("12/07", 47.9), ("12/08", 48.0)]
    chip(d, 70, 50, "再生数の推移 / 単位: 万回", fg=P, fill="#2a1436", border="#4d2b60")
    text(d, 68, 96, "公開から22日で48万回へ", 40, "#ffffff")
    text(d, 70, 152, "初動2日で全体の8割に到達し、その後は1日1,000〜2,000回の安定した積み上げ", 19, "#b7a6c6", 0)

    # chart area
    L, R, T, B = 130, 880, 212, 540
    d.line([(L, B), (R, B)], fill="#4a3558", width=2)
    d.line([(L, T), (L, B)], fill="#4a3558", width=2)
    for v in (0, 10, 20, 30, 40, 50):
        y = B - (v / 50) * (B - T)
        d.line([(L, y), (R, y)], fill="#2c1d38", width=1)
        text(d, L - 12, y - 12, str(v), 16, "#8b7a99", 0, anchor="ra")
    n = len(data)
    step = (R - L) / (n - 1)
    pts = [(L + i * step, B - (v / 50) * (B - T)) for i, (_, v) in enumerate(data)]
    d.polygon(pts + [(R, B), (L, B)], fill="#3a1436")
    d.line(pts, fill=P, width=4, joint="curve")
    for i, p in enumerate(pts):
        if i in (0, 1, 2, n - 1):
            d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill="#ffffff")
    # labels
    for i, lab in ((0, "11/16"), (6, "11/22"), (15, "12/01"), (22, "12/08")):
        text(d, L + i * step, B + 12, lab, 16, "#9c8bab", 0, anchor="ma")
    # annotations
    text(d, L + 120, T + 92, "初日 2.0万", 21, "#ffd166")
    text(d, L + 120, T + 122, "翌日 35.9万", 21, "#ffd166")

    # right stats
    d.rounded_rectangle([910, 210, 1130, 400], radius=16, fill="#2a1436", outline="#4d2b60", width=2)
    text(d, 934, 228, "12月8日時点", 20, "#c9a3b8", 0)
    text(d, 934, 262, "48.0万", 40, "#ffffff")
    text(d, 934, 314, "高評価 1.9万", 20, "#f0c3d6", 0)
    text(d, 934, 344, "コメント 2,733", 20, "#f0c3d6", 0)
    text(d, 934, 372, "高評価率 約4.1%", 18, "#a98fbb", 0)

    d.rounded_rectangle([910, 418, 1130, 540], radius=16, fill="#2a1436", outline="#4d2b60", width=2)
    text(d, 934, 436, "伸び方の特徴", 20, "#ffd166", 0)
    text(d, 934, 470, "初動2日で", 19, "#e6d6ef", 0)
    text(d, 934, 498, "全体の約8割", 19, "#e6d6ef", 0)

    d.rectangle([0, 596, W, H], fill="#0f0a17")
    text(d, 70, 616, "funwithst.blogspot.com  /  RESCENE 2027 SEASON'S GREETINGS Behind 再生推移", 18, "#7c6a8c", 0)
    im.save(os.path.join(HERE, "rescene-seasons-greetings-views.png"))


# ------------------------------------------------------ 5. Rescene reactions card
def img_rescene_reactions():
    im = grad("#1a0d24", "#2f1230")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    G = "#f4c95d"
    chip(d, 70, 50, "反応のポイント", fg=P, fill="#2a1436", border="#4d2b60")
    text(d, 68, 96, "ファンが反応した3つの理由", 40, "#ffffff")

    rows = [
        ("01", "リブの前髪とヘアスタイル", "前髪のある新しいスタイルに好意的な反応。普段と違う雰囲気が話題に"),
        ("02", "チアリーダー風のコンセプト", "明るいグループイメージと撮影コンセプトの組み合わせが自然だと評価"),
        ("03", "初のシーズングリーティング", "「先輩のを買っていた側から、撮る側になった」という舞台裏"),
    ]
    y = 162
    for num, title, desc in rows:
        d.rounded_rectangle([70, y, 790, y + 112], radius=16, fill="#2a1436", outline="#4d2b60", width=2)
        text(d, 92, y + 22, num, 32, P)
        text(d, 150, y + 16, title, 26, "#ffffff")
        text(d, 150, y + 58, desc, 18, "#c9b4d8", 0)
        y += 126

    # comment card
    d.rounded_rectangle([812, 176, 1130, 520], radius=18, fill="#3a1038", outline="#6b2456", width=2)
    text(d, 836, 196, "コメント 2,733件", 24, "#ffffff")
    d.line([(836, 236), (1106, 236)], fill="#6b2456", width=2)
    text(d, 836, 254, "スンンを控えた", 19, "#f0c3d6", 0)
    text(d, 836, 282, "ファンの応援コメント", 19, "#f0c3d6", 0)
    text(d, 836, 320, "約2,000", 34, G)
    text(d, 836, 364, "高評価 / 240件以上の返信", 18, "#c9a3b8", 0)
    d.line([(836, 406), (1106, 406)], fill="#6b2456", width=2)
    text(d, 836, 424, "日本語の応援コメントも", 19, "#f0c3d6", 0)
    text(d, 836, 452, "韓国語・英語・日本語が", 18, "#c9a3b8", 0)
    text(d, 836, 478, "同じコメント欄に並ぶ", 18, "#c9a3b8", 0)

    d.rectangle([0, 548, W, H], fill="#150a1c")
    text(d, 70, 570, "初動2日で36万回 / 高評価率 約4.1% / 12月8日時点", 19, "#a98fbb", 0)
    text(d, 70, 606, "funwithst.blogspot.com  /  RESCENE 2027 SEASON'S GREETINGS Behind", 18, "#7c6a8c", 0)
    im.save(os.path.join(HERE, "rescene-seasons-greetings-reactions.png"))


if __name__ == "__main__":
    img_quest_hero()
    img_quest_choice()
    img_rescene_hero()
    img_rescene_views()
    img_rescene_reactions()
    for n in ("meta-quest-3-3s-hero.png", "meta-quest-3-3s-choice.png",
              "rescene-seasons-greetings-hero.png", "rescene-seasons-greetings-views.png",
              "rescene-seasons-greetings-reactions.png"):
        p = os.path.join(HERE, n)
        im = Image.open(p)
        print(n, im.size, os.path.getsize(p))
