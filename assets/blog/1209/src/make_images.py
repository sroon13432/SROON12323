#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 Fun with Story (JA) 4 images, 1200x675."""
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
    lines, cur = [], ""
    for ch in s:
        t = cur + ch
        if tw(draw, t, font, stroke) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = ch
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


def txt(d, xy, s, size, fill, stroke=1, anchor=None):
    d.text(xy, s, font=f(size), fill=fill, stroke_width=stroke, stroke_fill=fill, anchor=anchor)


def chip(d, x, y, text, size=20, pad=16, fill="#1f2a3c", fg="#e6eefc", border=None):
    font = f(size)
    w = tw(d, text, font, 1) + pad * 2
    h = size + pad * 1.1
    d.rounded_rectangle([x, y, x + w, y + h], radius=h / 2, fill=fill, outline=border, width=2)
    d.text((x + pad, y + h / 2), text, font=font, fill=fg, anchor="lm", stroke_width=1, stroke_fill=fg)
    return w


def card(d, box, fill, border, radius=18, width=2):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=border, width=width)


# ------------------------------------------------------------------ 1. Steam
def img_steam():
    im = grad("#0a1120", "#182840")
    d = ImageDraw.Draw(im)
    A = "#66c0f4"
    d.ellipse([900, -180, 1420, 340], fill="#12203a")
    d.ellipse([1010, -70, 1310, 230], outline="#24507a", width=3)
    chip(d, 70, 60, "Steam / PCゲーム / Windows 11", size=19, fill="#16283f", fg=A, border="#2a4a6e")
    txt(d, (68, 122), "セーブデータが消えた", 56, "#ffffff")
    txt(d, (68, 192), "復元の順番と保存場所", 56, A)
    txt(d, (72, 274), "まずゲームを起動しない。次にクラウド → ローカルの順で探す。", 23, "#9fb3c8")

    steps = ["① 起動を止める", "② 現状をコピー", "③ クラウド確認", "④ ローカル復元"]
    x = 70
    for s in steps:
        x += chip(d, x, 320, s, size=18, pad=13, fill="#0f1c2e", fg="#dbe9f7", border="#2d4c6d") + 10

    card(d, [70, 382, 716, 600], "#0e1a2b", "#26405c")
    txt(d, (94, 396), "セーブの置き場所 4パターン", 23, "#ffffff")
    rows = [
        ("%LOCALAPPDATA%\\<ゲーム名>", "Unreal系に多い"),
        ("%APPDATA%\\<ゲーム名>", "インディー系に多い"),
        ("ドキュメント\\My Games\\<ゲーム名>", "大手タイトルに多い"),
        ("Steam\\userdata\\<ID>\\<AppID>\\remote", "クラウド同期の対象"),
    ]
    y = 434
    for p, note in rows:
        d.rectangle([94, y + 2, 98, y + 30], fill=A)
        txt(d, (110, y), p, 16, "#dbe9f7", stroke=0)
        txt(d, (110, y + 19), note, 13, "#7e93a8", stroke=0)
        y += 42

    card(d, [748, 382, 1130, 600], "#0d1728", "#2b496a")
    txt(d, (772, 396), "復元できる確率の目安", 22, "#ffffff")
    txt(d, (772, 434), "クラウドに残っていれば", 18, "#9fb3c8")
    txt(d, (772, 462), "ほぼ確実に戻せる", 28, A)
    d.line([(772, 512), (1106, 512)], fill="#26405c", width=2)
    txt(d, (772, 526), "上書き後は「以前のバージョン」", 18, "#cfe0f0")
    txt(d, (772, 556), "ファイル履歴 / .bak を探す", 18, "#cfe0f0")

    d.rectangle([0, 620, W, H], fill="#0a1424")
    txt(d, (70, 638), "funwithst.blogspot.com", 19, "#5f7d9b")
    txt(d, (1130, 638), "Steam セーブデータ復元", 19, A, anchor="ra")
    im.save(os.path.join(OUT, "steam-save-fukugen.png"))


# --------------------------------------------------------------- 2. Vivillon
def img_vivillon():
    im = grad("#0b2318", "#13412c")
    d = ImageDraw.Draw(im)
    Y = "#ffd54a"
    P = "#8ce0a8"
    d.ellipse([880, -190, 1420, 300], fill="#10351f")
    d.ellipse([980, -80, 1320, 220], outline="#2c6b46", width=3)
    chip(d, 70, 58, "ポケモンGO / ビビヨン / ポストカード", size=19, fill="#14392a", fg=Y, border="#2c5f42")
    txt(d, (68, 118), "ビビヨン 18模様の集め方", 52, "#ffffff")
    txt(d, (70, 186), "ポストカードをピン留め → コフキムシ → 進化", 23, "#a9d9b8")
    txt(d, (70, 222), "同じ地域のカード3枚で1匹目。アメは125個。", 23, P)

    # left: pin counts
    card(d, [70, 282, 430, 470], "#0e2c1f", "#2b5a40")
    txt(d, (94, 298), "ピン留め必要枚数", 22, "#ffffff")
    rows = [("1匹目", "3枚"), ("2匹目", "9枚"), ("3匹目以降", "15枚")]
    y = 336
    for k, v in rows:
        txt(d, (96, y), k, 21, "#cfe6d6")
        txt(d, (300, y), v, 24, Y)
        y += 40
    txt(d, (94, 452), "模様ごとに別カウント", 17, "#7fae90")

    # right: japan 5 patterns
    card(d, [70, 490, 1130, 600], "#0e2c1f", "#2b5a40")
    txt(d, (94, 502), "日本で出会える5模様", 21, Y)
    jp = [("みやび", "本州・四国・九州"), ("せつげん", "北海道・青森・北東北"),
          ("たいりく", "長崎西部"), ("スコール", "沖縄"), ("オーシャン", "小笠原")]
    x = 94
    for name, region in jp:
        w = 190
        d.rounded_rectangle([x, 530, x + w, 588], radius=10, fill="#123425", outline="#2b5a40", width=1)
        txt(d, (x + 12, 536), name, 20, "#ffffff")
        txt(d, (x + 12, 562), region, 15, "#9fd0b2")
        x += w + 10

    # middle-right: pattern grid
    card(d, [458, 282, 1130, 470], "#0e2c1f", "#2b5a40")
    txt(d, (480, 296), "全18模様（地域で決まる）", 21, "#ffffff")
    pats = ["はなぞの", "ひょうせつ", "ゆきぐに", "せつげん", "たいりく", "ていえん",
            "みやび", "モダン", "マリン", "ぐんとう", "こうや", "さじん",
            "たいが", "スコール", "サバンナ", "たいよう", "オーシャン", "ジャングル"]
    x0, y0 = 480, 332
    for i, p in enumerate(pats):
        cx = x0 + (i % 6) * 106
        cy = y0 + (i // 6) * 40
        col = Y if p in ("みやび", "せつげん", "たいりく", "スコール", "オーシャン") else "#cfe6d6"
        d.rounded_rectangle([cx, cy, cx + 98, cy + 30], radius=8,
                            fill="#17402c" if col == Y else "#102f21",
                            outline="#3a7a56" if col == Y else "#22432f", width=1)
        txt(d, (cx + 49, cy + 15), p, 16, col, anchor="mm")
    txt(d, (480, 452), "黄色は日本のカードで進む模様。残りは海外フレンドから。", 16, "#7fae90")

    d.rectangle([0, 616, W, H], fill="#0a1f15")
    txt(d, (70, 634), "funwithst.blogspot.com", 19, "#5f8a6f")
    txt(d, (1130, 634), "ビビヨン ポストカード攻略", 19, Y, anchor="ra")
    im.save(os.path.join(OUT, "pokemon-go-vivillon-map.png"))


# ----------------------------------------------------------- 3. RESCENE hero
def star(d, cx, cy, r, fill):
    pts = []
    import math
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.44
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)


def mic(d, cx, cy, s, fill="#f4c95d", shade="#d9a93c"):
    half = s * 0.23
    top, bot = cy - s * 0.72, cy + s * 0.02
    d.rounded_rectangle([cx - half, top, cx + half, bot], radius=half, fill=fill)
    for i in range(4):
        gy = top + (i + 1) * (bot - top) / 5.5
        d.line([(cx - half * 0.72, gy), (cx + half * 0.72, gy)], fill=shade, width=max(2, int(s * 0.018)))
    d.arc([cx - s * 0.42, cy - s * 0.36, cx + s * 0.42, cy + s * 0.34], 0, 180,
          fill=fill, width=max(4, int(s * 0.06)))
    d.rectangle([cx - s * 0.055, cy + s * 0.28, cx + s * 0.055, cy + s * 0.54], fill=shade)
    d.rounded_rectangle([cx - s * 0.24, cy + s * 0.54, cx + s * 0.24, cy + s * 0.64],
                        radius=max(3, int(s * 0.04)), fill=shade)


def img_rescene_hero():
    im = grad("#2a0b2b", "#4d1142")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    G = "#f4c95d"
    for r, a in ((560, "#390f36"), (430, "#4a1442"), (320, "#5d1a4e")):
        d.ellipse([1080 - r, 60 - r // 2, 1080 + r, 60 + r // 2], fill=a)
    txt(d, (72, 62), "RESCENE  /  2026 MBC 放送芸能大賞", 23, P)
    txt(d, (68, 104), "12.29  20:50", 84, "#ffffff")
    txt(d, (70, 200), "ミナミ MC  ×  ウォニ 授賞者", 40, G)
    d.rectangle([72, 272, 560, 276], fill=P)
    txt(d, (72, 296), "チョン・ヒョンム、チャン・ドヨンと3人で進行", 24, "#ffffff")
    txt(d, (72, 336), "授賞式にメンバー2人が同じ舞台へ", 24, "#ffd9e8")
    txt(d, (72, 386), "放送：韓国 MBC 12月29日（火）夜8時50分", 21, "#e6b7cd")

    # concert block
    d.rectangle([0, 446, W, 600], fill="#1e0820")
    txt(d, (72, 464), "初単独コンサート 〈NOTES : BLOOMING〉", 31, "#ffffff")
    txt(d, (72, 512), "ファンクラブ先行予約  12.10 (木) 20:00", 27, P)
    txt(d, (72, 550), "一般販売 12.11 (金) 20:00  /  2027.2.19-21 オリンピックホール", 20, "#c9a3b8")

    # right visual: mic + stars + card
    d.ellipse([812, 120, 1128, 436], fill="#3a1038", outline="#7a2a63", width=3)
    mic(d, 968, 300, 190)
    star(d, 862, 176, 26, G)
    star(d, 1088, 200, 20, P)
    star(d, 1076, 372, 15, "#ffd9e8")
    txt(d, (968, 455), "MC  &  PRESENTER", 20, "#ffd9e8", anchor="ma")

    d.rectangle([0, 600, W, H], fill="#160614")
    txt(d, (70, 620), "funwithst.blogspot.com", 19, "#8a6a84")
    txt(d, (1130, 620), "年末スケジュール＆予約ガイド", 19, P, anchor="ra")
    im.save(os.path.join(OUT, "rescene-mbc-awards-hero.png"))


# ------------------------------------------------------- 4. RESCENE timeline
def img_rescene_timeline():
    im = grad("#150f20", "#241231")
    d = ImageDraw.Draw(im)
    P = "#ff5fa2"
    G = "#f4c95d"
    B = "#8fd3ff"
    chip(d, 70, 52, "RESCENE / 2026.12 - 2027.2", size=19, fill="#251436", fg=P, border="#4a2a5e")
    txt(d, (68, 96), "日本から追う12月の予定", 40, "#ffffff")
    txt(d, (70, 150), "予約は2日間だけ。12月10日20時と11日20時（韓国時間）。", 21, "#b7a6c6")

    rows = [
        ("12/10 木", "20:00", "ファンクラブ先行予約（クーパンプレイ）", G),
        ("12/11 金", "20:00", "一般販売スタート / 東京ポップアップ開幕", G),
        ("12/12 土", "18:30", "MBC「遊ぶなら何する？」ソウル歌謡祭 本選", B),
        ("12/13 日", "—", "MUSIC BANK GLOBAL FESTIVAL IN JAPAN（東京）", B),
        ("12/14 月", "18:00", "Mnet Plus「#MYFIRSTMAMA」", B),
        ("12/29 火", "20:50", "MBC 放送芸能大賞（ミナミMC・ウォニ授賞者）", P),
        ("2/19-21", "—", "初単独コンサート〈NOTES : BLOOMING〉", P),
    ]
    y = 208
    d.rectangle([190, y + 10, 194, y + (len(rows) - 1) * 52 + 10], fill="#3b2750")
    for date, time, text, col in rows:
        d.ellipse([181, y + 2, 203, y + 24], fill=col)
        txt(d, (68, y), date, 19, "#cbb8d9")
        txt(d, (216, y - 4), text, 23, "#ffffff")
        if time != "—":
            txt(d, (216, y + 24), time + " KST", 16, col)
        y += 52

    card(d, [800, 206, 1130, 580], "#2a1436", "#4d2b60")
    txt(d, (824, 224), "予約前にそろえるもの", 23, "#ffffff")
    items = [
        "REMINE 会員（事前アンケート提出済み）",
        "クーパンWOW会員",
        "クーパンプレイ モバイルアプリ",
        "アプリ内の会員番号認証",
        "パスポートと同じローマ字表記",
    ]
    y = 266
    for it in items:
        d.ellipse([826, y + 6, 838, y + 18], fill=G)
        lines = wrap(d, it, f(17), 258)
        for i, ln in enumerate(lines):
            txt(d, (850, y + i * 20), ln, 17, "#e8dcee", stroke=0)
        y += 20 * len(lines) + 12
    d.line([(824, 462), (1106, 462)], fill="#5a3070", width=2)
    txt(d, (824, 474), "1人2枚・1アカウント1端末まで", 17, P)
    txt(d, (824, 516), "当日は本人確認とリストバンド", 17, "#c9b4d8")
    txt(d, (824, 546), "転売は不可", 17, "#c9b4d8")

    d.rectangle([0, 596, W, H], fill="#0f0a17")
    txt(d, (70, 616), "funwithst.blogspot.com  /  年末スケジュール・予約ガイド", 18, "#7c6a8c")
    im.save(os.path.join(OUT, "rescene-december-timeline.png"))


if __name__ == "__main__":
    img_steam()
    img_vivillon()
    img_rescene_hero()
    img_rescene_timeline()
    for n in ("steam-save-fukugen.png", "pokemon-go-vivillon-map.png",
              "rescene-mbc-awards-hero.png", "rescene-december-timeline.png"):
        print(n, os.path.getsize(os.path.join(OUT, n)))
