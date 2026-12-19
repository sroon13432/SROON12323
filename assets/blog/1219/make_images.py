#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-19 リセンヌ専用 日本語5篇 images, 1200x675 JPG (2 per post)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imgkit import (W, H, f, tw, wrap, grad, txt, chip, panel)
from PIL import ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))

BLUE = "#7fb6f0"
PINK = "#f2a8c8"
MINT = "#7fd8bd"
GOLD = "#f2cf8a"
LAV = "#b9a6f0"


def save_jpg(im, name):
    p = os.path.join(OUT, name + ".jpg")
    im.convert("RGB").save(p, "JPEG", quality=86, optimize=True, progressive=True)
    print("saved", name, im.size, os.path.getsize(p) // 1024, "KB")


def base_dark(c1="#0d1422", c2="#1f2f4a"):
    return grad((W, H), c1, c2)


def base_light(c1="#fbfcfe", c2="#e9eef5"):
    return grad((W, H), c1, c2)


def head(d, title, sub=None, h=100, fill="#142132", sub_fill="#9db4cf"):
    d.rectangle([0, 0, W, h], fill=fill)
    d.text((44, 16), title, font=f(30), fill="#ffffff")
    if sub:
        d.text((44, h - 28), sub, font=f(15), fill=sub_fill)


def rows(d, y0, cols, data, rowh=52, hl=None, hl_fill="#eef4fb"):
    for x, w, h in cols:
        d.text((x, y0), h, font=f(15), fill="#6b7a8c")
    d.line([(cols[0][0], y0 + 25), (W - 44, y0 + 25)], fill="#cfdae6", width=2)
    y = y0 + 35
    for i, row in enumerate(data):
        if hl is not None and i == hl:
            d.rectangle([cols[0][0] - 12, y, W - 36, y + rowh - 4], fill=hl_fill)
        for (x, w, _), cell in zip(cols, row):
            d.text((x, y + 9), cell[0], font=f(cell[1] if len(cell) > 1 else 18),
                   fill=cell[2] if len(cell) > 2 else "#22303f")
        d.line([(cols[0][0], y + rowh - 6), (W - 44, y + rowh - 6)], fill="#e2e9f1", width=1)
        y += rowh
    return y


# ============================================================ 1篇: 12月19日最新まとめ
def p1_hero():
    im = base_dark("#0c1220", "#1d3550")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=BLUE)
    chip(d, 58, 34, "2026.12.19 SAT ・ 最新まとめ", size=17, pad=15,
         fill="#1b2740", fg="#bcd6f5", border="#3f5877")
    txt(d, (58, 78), "12月19日、リセンヌ。", 52, "#ffffff")
    txt(d, (58, 144), "今日18:30 ミナミ ／ 24日 SBS ／ 29日 MBC ／ 22日 リムジンサービス", 22, "#d6e6fa")

    cards = [("18:30 今日", "MBC 95ソウル歌謡祭 2部", "ミナミ「君のための別れ」", BLUE),
             ("12/24 16:30", "SBS歌謡大祭典30th", "スペシャルステージ2種", MINT),
             ("12/29 20:50", "MBC放送芸能大賞", "ミナミMC・ウォニ カップル賞候補", GOLD),
             ("12/22 18:00", "リムジンサービス EP.248", "ミナミ×キム・チェウォン", PINK)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 386], "#16223a", border="#39526f")
        d.text((x + 18, 210), top, font=f(19), fill=color)
        lines = wrap(d, name, f(19), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 25), ln, font=f(19), fill="#ffffff")
        lines = wrap(d, sub, f(14), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 320 + i * 19), ln, font=f(14), fill="#9db4cf")
        x += 272

    panel(d, [58, 406, 1156, 500], "#1a2942", border="#445f80")
    d.text((82, 420), "12/18 夜｜カウモール初回（ウォニ） ／ キュリップ軟膏CM ／ CU×リセンヌ 1000日コラボ予告", font=f(17), fill="#dbe8f7")
    d.text((82, 454), "HMA 第1次投票 〜12/30 ／ Plus Chat RE:CAP 〜12/31 ／ D AWARDS 〜12/22・23", font=f(17), fill="#a9c2dc")

    d.text((58, 524), "昨晩のカウモール：「巨済アンニョン」「詐欺師ですね、これ」「LOVE ATTACK」の振付", font=f(19), fill="#ffffff")
    d.text((58, 562), "初回テーマは「地方の人々の集まり」。エスクプス、ホ・ソンテ、オーナー（T1）、ウォニ。", font=f(17), fill="#c5d8ee")
    d.text((58, 626), "※ 日時は各社発表にもとづきます。編成により変更の場合があります。", font=f(14), fill="#7d92ab")
    save_jpg(im, "rescene-dec19-news-hero")


def p1_timeline():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "12月19日〜26日 リセンヌの予定", "KST／日本との時差は0分")
    cols = [(44, 110, "日付"), (158, 70, "時刻"), (238, 600, "内容"), (850, 320, "場所・媒体")]
    data = [
        [("12/19 土", 16), ("15:00", 16), ("マイスターグッズ 対面ファンサイン会・映像通話", 16), ("会場非公開", 15)],
        [("12/19 土", 16), ("18:30", 16), ("MBC『遊ぶなら何する？』95ソウル歌謡祭 2部（ミナミ）", 16), ("MBC", 15)],
        [("12/20 日", 16), ("—", 16), ("デビュー1000日／新沙駅 電光板・タクシーシェルター広告開始", 16), ("新沙駅", 15)],
        [("12/22 火", 16), ("18:00", 16), ("KBS Kpop『リムジンサービス』EP.248（ミナミ×キム・チェウォン）", 16), ("KBS Kpop YouTube", 15)],
        [("12/24 木", 16), ("16:30", 16), ("SBS『2026歌謡大祭典30th』DAY1（スペシャルステージ2種）", 16), ("一山キンテックス", 15)],
        [("12/25 金", 16), ("23:59", 16), ("MBC放送芸能大賞 ベストカップル賞 投票締切", 16), ("MBC公式・M Ground", 15)],
        [("12/26 土", 16), ("21:20", 16), ("KBS『2026芸能大賞』（ウォニ・ミナミが授賞者）", 16), ("KBSホール", 15)],
    ]
    rows(d, 108, cols, data, rowh=46, hl=1)

    panel(d, [44, 476, 1156, 558], "#ffffff", border="#d5e0ec")
    d.text((68, 490), "投票の締切", font=f(18), fill="#5a7695")
    d.text((68, 520), "D AWARDS ベストグループ 12/22 16:00 ／ グローバルチョイス 12/23 16:00 ／ HMA 第1次 12/30", font=f(17), fill="#22303f")

    panel(d, [44, 572, 1156, 640], "#142132", border=None)
    d.text((68, 590), "12/19 18:30 の放送で、95ソウル歌謡祭の大賞まで発表されます。", font=f(19), fill="#dbe8f7")
    save_jpg(im, "rescene-dec19-week-timeline")


# ============================================================ 2篇: 2025年の無名時代
def p2_hero():
    im = base_dark("#1a1216", "#3a2a26")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=PINK)
    chip(d, 58, 34, "2025 ・ 無名の1年", size=17, pad=15,
         fill="#2a1c22", fg="#f3c2dc", border="#6b4a5e")
    txt(d, (58, 78), "2025年、売上は2.5倍。", 50, "#ffffff")
    txt(d, (58, 144), "『Glow Up』→『Dearest』→『lip bomb』／ 初動はHANTEOチャート基準", 22, "#f0d6e6")

    cards = [("2025.02.05", "ミニ2集", "Glow Up", "石けんの香り", "41,314枚", PINK),
             ("2025.07.02", "シングル2集", "Dearest", "雨上がりの草", "88,245枚", GOLD),
             ("2025.11.25", "ミニ3集", "lip bomb", "ベリーの香り", "104,406枚", MINT)]
    x = 58
    for date, kind, name, scent, num, color in cards:
        panel(d, [x, 196, x + 346, 404], "#241a20", border="#5f4458")
        d.text((x + 20, 210), date, font=f(19), fill=color)
        d.text((x + 20, 244), kind, font=f(16), fill="#b6a2a8")
        d.text((x + 20, 276), name, font=f(36), fill="#ffffff")
        d.text((x + 20, 328), scent, font=f(17), fill="#dccbe0")
        d.text((x + 20, 358), num, font=f(28), fill=color)
        x += 364

    panel(d, [58, 420, 1156, 506], "#1f161c", border="#6b4a5e")
    d.text((82, 434), "2026.01.06｜大韓民国ファーストブランド大賞 女性アイドル・ライジングスター部門", font=f(20), fill=PINK)
    d.text((82, 470), "2025年は音楽番組1位0回。評価が先、数字があとだった年。", font=f(18), fill="#eadff2")

    d.text((58, 530), "ビルボード 2025上半期ベストK-POPソング25（24位）「Glow Up」", font=f(19), fill="#ffffff")
    d.text((58, 566), "IZM『lip bomb』4点（5点満点） ／ 「Bloom」MV 約2,300万回", font=f(18), fill="#c5b0c8")
    d.text((58, 626), "※ 初動は発売後1週間のレコード販売量（HANTEOチャート）。", font=f(14), fill="#8b7699")
    save_jpg(im, "rescene-2025-unknown-hero")


def p2_table():
    im = base_light("#fffbfd", "#f2e8f0")
    d = ImageDraw.Draw(im)
    head(d, "2025年の3作を比べる", "初動（HANTEO）と香り・タイトル曲", fill="#3a1c30", sub_fill="#e0bfd0")
    cols = [(44, 130, "発売日"), (180, 220, "作品"), (402, 130, "香り"), (536, 160, "タイトル曲"), (700, 150, "初動"), (858, 300, "手応え")]
    data = [
        [("2025.02.05", 16), ("ミニ2集 Glow Up", 16), ("石けん", 16), ("Glow Up", 16), ("41,314枚", 17), ("ビルボード上半期25・HOT100 31位", 15)],
        [("2025.07.02", 16), ("シングル2集 Dearest", 16), ("雨上がりの草", 16), ("Deja Vu", 16), ("88,245枚", 17), ("前作の2倍以上、自己最高", 15)],
        [("2025.11.25", 16), ("ミニ3集 lip bomb", 16), ("ベリー", 16), ("Bloom", 16), ("104,406枚", 17), ("初の10万枚・IZM 4点", 15)],
    ]
    rows(d, 112, cols, data, rowh=62, hl=2)

    panel(d, [44, 340, 1156, 432], "#ffffff", border="#e2d3de")
    d.text((68, 354), "初動：41,314 → 88,245 → 104,406枚（約2.5倍）", font=f(23), fill="#3a1c30")
    d.text((68, 394), "活動は3月・7月・11月。ほぼ4か月ごとに1作を出し、次の作品で数字を伸ばしました。", font=f(17), fill="#4a3b45")

    panel(d, [44, 452, 1156, 540], "#ffffff", border="#e2d3de")
    d.text((68, 466), "香りの並び", font=f(18), fill="#5a4760")
    d.text((68, 498), "花（2024.03）→ 海（2024.08）→ 石けん（2025.02）→ 草（2025.07）→ ベリー（2025.11）→ ムスク（2026.11）", font=f(17), fill="#22303f")

    panel(d, [44, 560, 1156, 640], "#3a1c30", border=None)
    d.text((68, 574), "2025年11月25日の言葉：「『LOVE ATTACK』を超える音源の順位を記録したい」", font=f(19), fill="#f6dce8")
    d.text((68, 606), "その約束が叶うのは、7月8日のことでした。", font=f(17), fill="#d9bfcd")
    save_jpg(im, "rescene-2025-3albums-table")


# ============================================================ 3篇: 1000日ウィーク
def p3_hero():
    im = base_dark("#0b1718", "#16423c")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=MINT)
    chip(d, 58, 34, "2026.12.20 ・ デビュー1000日", size=17, pad=15,
         fill="#123028", fg="#b6efd8", border="#356b5c")
    txt(d, (58, 78), "1000日ウィーク。", 52, "#ffffff")
    txt(d, (58, 144), "12月19日〜27日｜海外ファンが押さえる4つ", 24, "#cfeede")

    cards = [("12/20 日", "デビュー1000日", "新沙駅 電光板 〜1/2\nタクシーシェルター 〜1/19", MINT),
             ("12/17〜27", "聖水ポップアップ", "予約不要・入場無料\n手書きレターはがき（先着）", PINK),
             ("12/18 予告", "CU×リセンヌ", "商品14種・シール190種\n発売日は未発表", GOLD),
             ("12/22 16:00", "D AWARDS 締切", "ベストグループ（女性）\nアイドルピック", BLUE)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 388], "#102a26", border="#356b5c")
        d.text((x + 18, 210), top, font=f(19), fill=color)
        lines = wrap(d, name, f(20), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 26), ln, font=f(20), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 312 + i * 22), ln, font=f(14), fill="#9dc4b7")
        x += 272

    panel(d, [58, 408, 1156, 496], "#123028", border="#356b5c")
    d.text((82, 422), "締切カレンダー：12/22 D AWARDS ／ 12/25 MBC ベストカップル ／ 12/30 HMA 第1次 ／ 12/31 RE:CAP", font=f(17), fill="#d6e9e3")
    d.text((82, 454), "写真展「滿香（マンヒャン）」12/18〜20 ドインアート（ファン主催・非公式）", font=f(16), fill="#9dc4b7")

    d.text((58, 520), "聖水ポップアップ：ソウル城東区ヨンムジャンギル73 プレイエックス・スタジオ", font=f(18), fill="#ffffff")
    d.text((58, 556), "開幕日からオープンランの列。大型グラビア、4つの香りの体験ゾーンと音源。", font=f(17), fill="#c5e3da")
    d.text((58, 626), "※ 価格・特典は公式告知と来場者の後記にもとづきます。", font=f(14), fill="#83a79b")
    save_jpg(im, "rescene-1000days-week-hero")


def p3_calendar():
    im = base_light("#fbfdfc", "#e8f1ed")
    d = ImageDraw.Draw(im)
    head(d, "1000日ウィーク カレンダー｜12月19日〜27日", "日付順／KST・日本との時差なし", fill="#173a34", sub_fill="#a9cdc1")
    cols = [(44, 130, "日付"), (180, 720, "予定"), (910, 250, "場所")]
    data = [
        [("12/19 土", 16), ("マイスターグッズ 対面ファンサイン会・1対1映像通話（15:00）", 16), ("会場非公開", 15)],
        [("12/19 土", 16), ("18:30 MBC『遊ぶなら何する？』95ソウル歌謡祭 2部（ミナミ）", 16), ("MBC", 15)],
        [("12/19〜20", 16), ("写真展「滿香（マンヒャン）」", 16), ("ドインアート（瑞草）", 15)],
        [("12/20 日", 16), ("デビュー1000日／新沙駅 電光板・タクシーシェルター広告開始", 16), ("新沙駅", 15)],
        [("12/22 火", 16), ("18:00 KBS Kpop『リムジンサービス』EP.248", 16), ("YouTube", 15)],
        [("12/24 木", 16), ("16:30 SBS『2026歌謡大祭典30th』DAY1", 16), ("一山キンテックス", 15)],
        [("12/26 土", 16), ("21:20 KBS『2026芸能大賞』（ウォニ・ミナミ）", 16), ("KBSホール", 15)],
        [("12/27 日", 16), ("20:00 聖水ポップアップ終了", 16), ("プレイエックス", 15)],
    ]
    rows(d, 108, cols, data, rowh=44, hl=3)

    panel(d, [44, 506, 1156, 628], "#173a34", border=None)
    d.text((68, 520), "1000日ウィークの締切", font=f(19), fill="#c8e8dc")
    d.text((68, 552), "12/22 16:00 D AWARDS ベストグループ ／ 12/23 16:00 グローバルチョイス", font=f(17), fill="#e6f3ee")
    d.text((68, 582), "12/25 23:59 MBC ベストカップル ／ 12/30 HMA 第1次 ／ 12/31 Plus Chat RE:CAP", font=f(17), fill="#c8e8dc")
    save_jpg(im, "rescene-1000days-week-calendar")


# ============================================================ 4篇: PULSE 5曲
def p4_hero():
    im = base_dark("#150f22", "#3a2a52")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=LAV)
    chip(d, 58, 34, "MINI 4TH ALBUM ・ 2026.11.03 ・ PULSE", size=17, pad=15,
         fill="#241a38", fg="#dcc6f5", border="#5f4a80")
    txt(d, (58, 78), "PULSE、5曲。", 54, "#ffffff")
    txt(d, (58, 146), "「最後まで残る香り」から、「翼を渡す」まで", 24, "#e4d3f2")

    tracks = [("01", "Finest Thing", "最後まで残る香り（英語詞）", LAV),
              ("02", "With", "声で呼び合う、再び打ち始める心（TITLE）", PINK),
              ("03", "白花繚乱（Inside Out）", "真冬に咲いた花、内側から外へ", MINT),
              ("04", "MEME", "違う二人が、同じコードで笑う", BLUE),
              ("05", "Dragon", "騎士がドラゴンに翼を渡す（3:40）", GOLD)]
    y = 198
    for num, name, sub, color in tracks:
        panel(d, [58, y, 1156, y + 62], "#1e1630", border="#4a3a66")
        d.text((78, y + 12), num, font=f(24), fill=color)
        d.text((130, y + 12), name, font=f(24), fill="#ffffff")
        d.text((520, y + 18), sub, font=f(17), fill="#c9b8de")
        y += 72

    panel(d, [58, 570, 1156, 634], "#241a38", border="#5f4a80")
    d.text((80, 586), "全5曲 ／ メインの香り：ムスク ／ 初動 60万枚 ／ タイトル曲「With」は音楽番組5冠", font=f(18), fill="#e6d8f4")
    save_jpg(im, "rescene-pulse-5songs-hero")


def p4_table():
    im = base_light("#fbfaff", "#efe6f7")
    d = ImageDraw.Draw(im)
    head(d, "『PULSE』5曲｜意味とクレジット", "2026.11.03 発売", fill="#3a1b3a", sub_fill="#dcc0e4")
    cols = [(44, 36, "#"), (84, 250, "曲"), (340, 200, "ひとことで"), (544, 230, "作詞"), (778, 378, "作曲・編曲")]
    data = [
        [("1", 17), ("Finest Thing", 16), ("最後まで残る香りを選ぶ", 14), ("イ・ジュホン、ド・プルキム", 14), ("Kes Kamara、Billen Ted ほか", 14)],
        [("2", 17), ("With", 16), ("声で呼び合う、再び打つ心", 14), ("パン・ヘヒョン ほか", 14), ("Gusten Dahlqvist、Arineh Karimi ほか", 13)],
        [("3", 17), ("白花繚乱（Inside Out）", 16), ("真冬に咲く花、内から外へ", 14), ("イ・ジュホン、ド・プルキム ほか", 13), ("Moonshine、EJAE ほか", 14)],
        [("4", 17), ("MEME", 16), ("違っても笑いのつぼは同じ", 14), ("イ・ジュホン、ド・プルキム ほか", 13), ("mOnSteR nO.9、Voradory ほか", 14)],
        [("5", 17), ("Dragon", 16), ("騎士がドラゴンに翼を渡す", 14), ("イ・ジュホン、ド・プルキム ほか", 13), ("Felix Back、Christoffer Jonsson", 14)],
    ]
    rows(d, 112, cols, data, rowh=58, hl=2)

    panel(d, [44, 430, 1156, 520], "#ffffff", border="#e0d0ea")
    d.text((68, 444), "並び順の物語", font=f(18), fill="#5a4760")
    d.text((68, 478), "最後まで残る香り → 呼び合う声 → 冬に咲く花 → おたがいの冬を溶かす → 翼を広げて高く", font=f(18), fill="#22303f")

    panel(d, [44, 540, 1156, 634], "#3a1b3a", border=None)
    d.text((68, 554), "「白花繚乱」はミナミが書いた四字熟語から。副題 Inside Out はリブが説明。", font=f(18), fill="#f0d9ef")
    d.text((68, 590), "「With」：発売2時間でMelonトップ100 1位。11月22日は5,221点で2週連続1位。", font=f(17), fill="#d6bfd9")
    save_jpg(im, "rescene-pulse-5songs-table")


# ============================================================ 5篇: 韓国で愛される理由
def p5_hero():
    im = base_dark("#0d1a14", "#24402f")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=GOLD)
    chip(d, 58, 34, "SEGYE ILBO ・ 2026.12.19 ・「努力する青春」", size=17, pad=15,
         fill="#1b2c22", fg="#e8d7a8", border="#5c6f52")
    txt(d, (58, 78), "「私も耐えれば届くかな」", 46, "#ffffff")
    txt(d, (58, 140), "韓国がリセンヌに拍手を送った理由", 26, "#e2ecd9")

    cards = [("904位 → 1位", "LOVE ATTACK 逆走", "2024.09 → 2026.07.08", MINT),
             ("61日間", "Melon 集計 1位", "2026.05.11〜09.30", GOLD),
             ("5分", "初単独コンサート", "ソウル3回 全席完売", PINK),
             ("6週連続", "アチャランキング 1位", "12月1週（12/7〜13）", BLUE)]
    x = 58
    for big, name, sub, color in cards:
        panel(d, [x, 194, x + 254, 366], "#182a20", border="#4d6350")
        d.text((x + 18, 210), big, font=f(30), fill=color)
        d.text((x + 18, 264), name, font=f(18), fill="#eef5ea")
        d.text((x + 18, 302), sub, font=f(14), fill="#a9bda9")
        x += 272

    d.text((58, 390), "世界日報が並べたのは、リセンヌ、ベスティ、トースト店のアルバイト映像（4,000万回）。", font=f(18), fill="#ffffff")
    d.text((58, 430), "「出身の背景が成功に影響する」69.5% ／ 「遅れて成し遂げた成功も価値がある」81.4%", font=f(17), fill="#c7d9c3")
    d.text((58, 470), "「中小企画会社の出身という背景が、かえって一つになった」——大衆音楽評論家 チョ・ヘリム", font=f(17), fill=GOLD)
    d.text((58, 520), "2026.11.14 MMA 3冠 ／ 11.20 MAMA ベスト・オブ・ネクスト ／ 12.05〜06 AAA 2冠", font=f(18), fill="#ffffff")
    d.text((58, 558), "12.13 女性グループブランド評判 1位（885万点・肯定率94.5%）", font=f(17), fill="#b9cfba")
    d.text((58, 626), "※ 引用は世界日報（2026年12月19日付）の記事の要約・翻訳にもとづきます。", font=f(14), fill="#8aa38c")
    save_jpg(im, "rescene-korea-love-hero")


def p5_timeline():
    im = base_light("#fbfdf9", "#eaf1e6")
    d = ImageDraw.Draw(im)
    head(d, "2026年、逆走の1年", "904位から、受賞と完売まで", fill="#26402f", sub_fill="#b4cdb8")
    cols = [(44, 130, "時期"), (180, 640, "出来事"), (830, 320, "数字・場所")]
    data = [
        [("2026.02", 16), ("ウォニの個人YouTubeチャンネルが始まる", 16), ("YouTube", 15)],
        [("2026.05", 16), ("「巨済ヤホー」が広がる。27日、338日ぶりに音楽番組", 16), ("5月27日", 15)],
        [("2026.07.08", 16), ("「LOVE ATTACK」がMelonトップ100で1位", 17), ("累計1,642時間", 14)],
        [("2026.07.14", 16), ("初の音楽番組1位（THE SHOW）。25日、地上波初1位", 16), ("ショー! 音楽中心", 15)],
        [("2026.11.03", 16), ("ミニ4集『PULSE』「With」。初動60万枚", 16), ("2時間でトップ100 1位", 14)],
        [("2026.11.14", 16), ("MMA2026で3冠。20日、MAMA「ベスト・オブ・ネクスト」", 16), ("11月14日・20日", 15)],
        [("2026.12.05", 16), ("AAA 2026で2冠（アイコニック・アーティスト、ベスト）", 16), ("12月5〜6日", 15)],
        [("2026.12.14", 16), ("初の単独コンサート ソウル3回が5分で全席完売", 16), ("大田・光州・釜山へ", 14)],
        [("2026.12.17", 16), ("アチャランキング6週連続1位。芸能10大ニュースに逆走", 16), ("16,444点", 15)],
        [("2026.12.19", 16), ("世界日報が「努力する青春」としてリセンヌを特集", 16), ("世界日報", 15)],
    ]
    rows(d, 108, cols, data, rowh=42, hl=2)

    panel(d, [44, 574, 1156, 630], "#26402f", border=None)
    d.text((68, 590), "2024年のデビューから2025年まで、音楽番組1位は0回。2026年に記録がまとめて動きました。", font=f(18), fill="#e7f1e2")
    save_jpg(im, "rescene-korea-reverse-2026-timeline")


if __name__ == "__main__":
    p1_hero()
    p1_timeline()
    p2_hero()
    p2_table()
    p3_hero()
    p3_calendar()
    p4_hero()
    p4_table()
    p5_hero()
    p5_timeline()
