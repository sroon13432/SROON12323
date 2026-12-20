#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 リセンヌ専用 日本語5篇 images, 1200x675 JPG (2 per post)."""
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


# ============================================================ 1篇: 12月20日デビュー1000日
def p1_hero():
    im = base_dark("#0c1220", "#1d3550")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=BLUE)
    chip(d, 58, 34, "2026.12.20 SUN ・ デビュー1000日", size=17, pad=15,
         fill="#1b2740", fg="#bcd6f5", border="#3f5877")
    txt(d, (58, 78), "12月20日、1000日目。", 52, "#ffffff")
    txt(d, (58, 144), "ミナミ 最高人気スター賞 ／ ウォニ療養 ／ 新沙駅広告 ／ 21:00 X総攻撃", 21, "#d6e6fa")

    cards = [("12/19 18:30", "ミナミ 最高人気スター賞", "「君のための別れ」\n大賞はロイキム", GOLD),
             ("12/20 今日", "デビュー1000日", "2024.03.26 デビュー\n電光板 12/18〜31", BLUE),
             ("12/20 21:00", "X 実時間総攻撃", "ハッシュタグは当日案内\n写真展は19時まで", PINK),
             ("12/22〜31", "年末ステージ4つ", "SBS 12/24 ／ KBS 12/26\nMBC 12/29・12/31", MINT)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 386], "#16223a", border="#39526f")
        d.text((x + 18, 210), top, font=f(19), fill=color)
        lines = wrap(d, name, f(19), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 25), ln, font=f(19), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 306 + i * 21), ln, font=f(14), fill="#9db4cf")
        x += 272

    panel(d, [58, 406, 1156, 500], "#1a2942", border="#445f80")
    d.text((82, 420), "12/19 18:30 MBC『遊ぶなら何する？』「'95ソウル歌謡祭」2部 ／ ミナミ：キム・ヘリム「君のための別れ」", font=f(16), fill="#dbe8f7")
    d.text((82, 456), "ウォニ：感冒・発熱で療養、19日のファンサイン会を欠席。20日「Miss you so much」", font=f(16), fill="#a9c2dc")

    d.text((58, 524), "今日のソウル：新沙駅 電光板（12/18〜31）・タクシーシェルター（12/20〜1/19）・写真展「滿香」最終日", font=f(18), fill="#ffffff")
    d.text((58, 562), "次の予定：12/22 18:00 リムジンサービス EP.248 ／ 12/24 16:30 SBS歌謡大祭典30th DAY1", font=f(18), fill="#c5d8ee")
    d.text((58, 626), "※ 日時は各社発表にもとづきます。編成により変更の場合があります。", font=f(14), fill="#7d92ab")
    save_jpg(im, "rescene-dec20-1000days-hero")


def p1_timeline():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "12月20日〜31日 リセンヌの予定", "KST／日本との時差は0分")
    cols = [(44, 100, "日付"), (148, 70, "時刻"), (228, 620, "内容"), (860, 300, "場所・媒体")]
    data = [
        [("12/20 日", 15), ("12:00", 15), ("写真展「滿香」最終日（〜19:00）", 15), ("ドインアート", 14)],
        [("12/20 日", 15), ("21:00", 15), ("X 実時間トレンド総攻撃", 15), ("X（旧Twitter）", 14)],
        [("12/22 火", 15), ("18:00", 15), ("KBS Kpop『リムジンサービス』EP.248（ミナミ）", 15), ("KBS Kpop YouTube", 14)],
        [("12/24 木", 15), ("16:30", 15), ("SBS『2026歌謡大祭典30th』DAY1（スペシャル2種）", 15), ("一山キンテックス", 14)],
        [("12/25 金", 15), ("23:59", 15), ("MBC放送芸能大賞 ベストカップル賞 投票締切", 15), ("MBC公式・M Ground", 14)],
        [("12/26 土", 15), ("21:20", 15), ("KBS『2026芸能大賞』（ウォニ・ミナミ授賞者）", 15), ("KBSホール", 14)],
        [("12/27 日", 15), ("13:00", 15), ("2027シーズングリーティング サイン会（当選40名）", 15), ("非公開", 14)],
        [("12/29 火", 15), ("20:50", 15), ("MBC『2026放送芸能大賞』（ミナミMC）", 15), ("MBC", 14)],
        [("12/30 水", 15), ("20:30", 15), ("ミュージックバンク グローバルフェスティバル in ジャパン", 15), ("KBS 2TV・Wavve", 14)],
        [("12/31 木", 15), ("20:50", 15), ("MBC『2026歌謡大祭典：シャラウト』", 15), ("MBC", 14)],
    ]
    rows(d, 108, cols, data, rowh=38, hl=3)

    panel(d, [44, 556, 1156, 640], "#142132", border=None)
    d.text((68, 570), "新沙駅：電光板 12/18〜31（B13） ／ タクシーシェルター 12/20〜1/19（6番出口前）", font=f(18), fill="#e6eefb")
    d.text((68, 602), "写真展「滿香（マンヒャン）」はファン主催の非公式展。入場料1万ウォン。12/20は12:00〜19:00。", font=f(15), fill="#9db4cf")
    save_jpg(im, "rescene-dec20-week-timeline")


# ============================================================ 2篇: デビュー最初の100日
def p2_hero():
    im = base_dark("#1a1216", "#3a2a26")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=PINK)
    chip(d, 58, 34, "2024.03.26 → 07.10 ・ 最初の100日", size=17, pad=15,
         fill="#2a1c22", fg="#f3c2dc", border="#6b4a5e")
    txt(d, (58, 78), "デビュー最初の100日。", 50, "#ffffff")
    txt(d, (58, 144), "5人が最初にファンと出会った方法", 24, "#f0d6e6")

    cards = [("4/22", "ミニファンミーティング", "アリランのロビー 60名\nお弁当を直接手渡し", PINK),
             ("5/18", "漢江バスキング", "「UhUh」パフォーマンス映像\n公式YouTubeで公開", MINT),
             ("5/9・5/14", "SCENT Room", "3D空間オープン\nMV 1,000万回ライブ", BLUE),
             ("7/10", "ファンダム名 リマイン", "100日記念ライブで発表\nREMIND＋RESCENE＋MINE", GOLD)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 386], "#241a20", border="#5f4458")
        d.text((x + 18, 210), top, font=f(19), fill=color)
        lines = wrap(d, name, f(19), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 25), ln, font=f(19), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 310 + i * 21), ln, font=f(14), fill="#b9a2ad")
        x += 272

    panel(d, [58, 406, 1156, 500], "#1f161c", border="#6b4a5e")
    d.text((82, 420), "6/11 報道：「ファンコミュニケーションの教科書」 ／ 6/26 最初のOST「Counting Star」", font=f(18), fill="#f6dce8")
    d.text((82, 456), "5/9 3D空間「SCENT Room」 ／ 5/14「UhUh」MV 1,000万回記念ライブ ／ 5/25 ウォニ誕生日カフェ訪問", font=f(16), fill="#d9bfcd")

    d.text((58, 524), "4月22日の60人から、7月10日の名前まで。舞台の外で作った信頼が、1000日後の初単独コンサートへ。", font=f(18), fill="#ffffff")
    d.text((58, 562), "6/8 ウォニ初の単独YouTubeライブ ／ 7/10 100日記念ライブでファンダム名「リマイン（REMINE）」発表", font=f(17), fill="#c5b0c8")
    d.text((58, 626), "※ 日付・内容は当時の公式告知と報道にもとづきます。", font=f(14), fill="#8b7699")
    save_jpg(im, "rescene-first100days-hero")


def p2_timeline():
    im = base_light("#fffbfd", "#f2e8f0")
    d = ImageDraw.Draw(im)
    head(d, "デビュー最初の100日 年表", "2024年3月26日〜7月10日", fill="#3a1c30", sub_fill="#e0bfd0")
    cols = [(44, 110, "日付"), (160, 660, "出来事"), (828, 320, "場所・媒体")]
    data = [
        [("2024.03.26", 15), ("デビュー、ショーケースで「YoYo」「UhUh」を初披露", 15), ("Yes24ライブホール", 14)],
        [("2024.03.29", 15), ("初の音楽番組『ミュージックバンク』出演", 15), ("KBS 2TV", 14)],
        [("2024.04.22", 15), ("最初のミニファンミーティング。来場者にお弁当を手渡し", 15), ("アリラングクチェバンサン", 14)],
        [("2024.04.26", 15), ("デビュー1か月記念ライブ", 15), ("公式YouTube", 14)],
        [("2024.05.09", 15), ("3D空間「SCENT Room」オープン", 15), ("エリペックス", 14)],
        [("2024.05.14", 15), ("「UhUh」MV 1,000万回記念ライブ", 15), ("公式YouTube", 14)],
        [("2024.05.18", 15), ("漢江バスキング「UhUh」の映像を公開", 15), ("公式YouTube", 14)],
        [("2024.05.25", 15), ("ウォニが誕生日カフェをサプライズ訪問", 15), ("ソウル", 14)],
        [("2024.06.26", 15), ("最初のOST「Counting Star」を発表", 15), ("SBS『The Magic Star』", 14)],
        [("2024.07.10", 15), ("100日記念ライブ、ファンダム名「リマイン」を発表", 15), ("公式YouTube", 14)],
    ]
    rows(d, 108, cols, data, rowh=42, hl=2)

    panel(d, [44, 566, 1156, 640], "#3a1c30", border=None)
    d.text((68, 580), "4月22日のロビー、5月18日の漢江、7月10日のライブ。そのどれもが、いまのリマインの始まりにあります。", font=f(18), fill="#f6dce8")
    d.text((68, 610), "100日目は7月3日。公式の100日記念ライブとファンダム名の発表は7月10日でした。", font=f(14), fill="#d9bfcd")
    save_jpg(im, "rescene-first100days-timeline")


# ============================================================ 3篇: 年末ステージの見方
def p3_hero():
    im = base_dark("#0b1718", "#1a3c4a")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=MINT)
    chip(d, 58, 34, "2026.12.24 → 12.31 ・ 年末ステージ", size=17, pad=15,
         fill="#123028", fg="#b6efd8", border="#356b5c")
    txt(d, (58, 78), "年末ステージの見方。", 52, "#ffffff")
    txt(d, (58, 144), "海外から見る4大放送＋1 ／ 聖水ポップアップは12/27まで", 22, "#cfeede")

    cards = [("12/24 16:30", "SBS 歌謡大祭典30th", "DAY1 スペシャル2種\n日本：U-NEXT独占ライブ", MINT),
             ("12/26 21:20", "KBS 芸能大賞", "ウォニ・ミナミ授賞者\n日本：KBS World 21:00", GOLD),
             ("12/29 20:50", "MBC 放送芸能大賞", "ミナミMC ／ ウォニ授賞者\nベストカップル投票 12/25", PINK),
             ("12/31 20:50", "MBC 歌謡大祭典", "シャラウト ／ ムニバース\n世界配信予定", BLUE)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 388], "#102a26", border="#356b5c")
        d.text((x + 18, 210), top, font=f(19), fill=color)
        lines = wrap(d, name, f(19), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 25), ln, font=f(19), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 306 + i * 21), ln, font=f(14), fill="#9dc4b7")
        x += 272

    panel(d, [58, 406, 1156, 500], "#123028", border="#356b5c")
    d.text((82, 420), "12/30 20:30 KBS2『ミュージックバンク グローバルフェスティバル in ジャパン』（12/13 東京公演）も放送", font=f(16), fill="#d6e9e3")
    d.text((82, 456), "韓国国内の観覧募集：KBS 12/20締切 ／ MBC放送芸能大賞 12/23締切（当選発表 12/25）", font=f(16), fill="#9dc4b7")

    d.text((58, 524), "聖水ポップアップ：12/17〜27 10:00〜20:00 プレイエックス・スタジオ（予約不要）", font=f(18), fill="#ffffff")
    d.text((58, 562), "CU×リセンヌ：商品14種・シール190種の予告のみ（発売日・価格は未発表）", font=f(18), fill="#c5e3da")
    d.text((58, 626), "※ 放送・配信の予定は各社の発表にもとづきます。変更の場合があります。", font=f(14), fill="#83a79b")
    save_jpg(im, "rescene-year-end-watch-hero")


def p3_table():
    im = base_light("#fbfdfc", "#e8f1ed")
    d = ImageDraw.Draw(im)
    head(d, "海外から見る年末4大放送＋1", "2026年12月20日時点／KST・JSTは同じ時刻", fill="#173a34", sub_fill="#a9cdc1")
    cols = [(44, 110, "日時"), (160, 270, "番組"), (438, 170, "韓国"), (616, 540, "日本・海外")]
    data = [
        [("12/24 16:30", 15), ("SBS 歌謡大祭典30th DAY1", 15), ("SBS TV", 14), ("日本：U-NEXT独占 ／ 台湾：CATCHPLAY+", 14)],
        [("12/26 21:20", 15), ("KBS 芸能大賞", 15), ("KBS 2TV", 14), ("KBS World 21:00〜（予定）", 14)],
        [("12/29 20:50", 15), ("MBC 放送芸能大賞", 15), ("MBC TV", 14), ("公式の海外配信は確認されていません", 14)],
        [("12/30 20:30", 15), ("ミュージックバンク in ジャパン", 15), ("KBS 2TV・Wavve", 14), ("日本の放送・配信は未発表", 14)],
        [("12/31 20:50", 15), ("MBC 歌謡大祭典：シャラウト", 15), ("MBC TV", 14), ("ムニバースで世界配信予定（詳細追って）", 14)],
    ]
    rows(d, 108, cols, data, rowh=58, hl=0)

    panel(d, [44, 456, 1156, 536], "#ffffff", border="#d5e0ec")
    d.text((68, 470), "聖水ポップアップ：12/17〜27 10:00〜20:00", font=f(18), fill="#173a34")
    d.text((68, 500), "ソウル城東区ヨンムジャンギル73 プレイエックス・スタジオ（予約不要・現地限定の特典あり）", font=f(15), fill="#22303f")

    panel(d, [44, 548, 1156, 640], "#173a34", border=None)
    d.text((68, 562), "CU×リセンヌ：12/18予告 — 商品14種・シール190種", font=f(18), fill="#c8e8dc")
    d.text((68, 594), "発売日・価格・シールの配布方式は12/20時点で未発表。公式チャンネルの新告知を待ちましょう。", font=f(15), fill="#e6f3ee")
    save_jpg(im, "rescene-year-end-watch-table")


# ============================================================ 4篇: 名曲ガイド 隣の12曲
def p4_hero():
    im = base_dark("#150f22", "#3a2a52")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=LAV)
    chip(d, 58, 34, "DISCOGRAPHY ・ タイトル曲の隣の12曲", size=17, pad=15,
         fill="#241a38", fg="#dcc6f5", border="#5f4a80")
    txt(d, (58, 78), "タイトル曲の、隣の12曲。", 50, "#ffffff")
    txt(d, (58, 142), "Re:Scene → SCENEDROME → Glow Up → Dearest → lip bomb", 21, "#e4d3f2")

    left = [("01", "YoYo", "Re:Scene"), ("02", "Lucky you", "SCENEDROME"),
            ("03", "Pinball", "SCENEDROME"), ("04", "New World", "SCENEDROME"),
            ("05", "CRASH", "Glow Up"), ("06", "Going on", "Glow Up")]
    right = [("07", "In my lotion", "Glow Up"), ("08", "Cotton Candy", "Glow Up"),
             ("09", "Mood", "Dearest"), ("10", "Love Echo", "lip bomb"),
             ("11", "Hello XO", "lip bomb"), ("12", "MVP", "lip bomb")]
    for col, x0 in ((left, 58), (right, 608)):
        y = 186
        for num, name, album in col:
            panel(d, [x0, y, x0 + 534, y + 54], "#1e1630", border="#4a3a66")
            d.text((x0 + 16, y + 14), num, font=f(22), fill=LAV)
            d.text((x0 + 64, y + 13), name, font=f(22), fill="#ffffff")
            d.text((x0 + 320, y + 18), album, font=f(14), fill="#c9b8de")
            y += 62

    panel(d, [58, 568, 1156, 634], "#241a38", border="#5f4a80")
    d.text((80, 582), "OST 5曲：Counting Star ／ BamBamBam ／ Love Frequency ／ Higher ／ Magic", font=f(16), fill="#e6d8f4")
    d.text((80, 606), "コラボ：Busy Boy ／ TATA（ミナミ） ／ Love Again（ゼナ） ・ 5人の声の聴きどころも解説", font=f(15), fill="#c9b8de")
    save_jpg(im, "rescene-bside-hero")


def p4_table():
    im = base_light("#fbfaff", "#efe6f7")
    d = ImageDraw.Draw(im)
    head(d, "隣の12曲 早見表", "アルバム順 ／ タイトル曲以外", fill="#3a1b3a", sub_fill="#dcc0e4")
    cols = [(44, 36, "#"), (84, 210, "曲"), (300, 230, "アルバム"), (540, 620, "ひとこと")]
    data = [
        [("1", 14), ("YoYo", 15), ("Re:Scene 2024.03", 13), ("夢と現実の境目から、花の香りで招く先公開曲", 14)],
        [("2", 14), ("Lucky you", 15), ("SCENEDROME 2024.08", 13), ("街の視線を浴びる、アイコニックな1曲目", 14)],
        [("3", 14), ("Pinball", 15), ("SCENEDROME 2024.08", 13), ("片思いをピンボールに例えたダブルタイトル", 14)],
        [("4", 14), ("New World", 15), ("SCENEDROME 2024.08", 13), ("MZ人魚が街へ。アトランタベースのヒップホップ", 14)],
        [("5", 14), ("CRASH", 15), ("Glow Up 2025.02", 13), ("メンバーの面談から生まれた、積み重なるコーラス", 14)],
        [("6", 14), ("Going on", 15), ("Glow Up 2025.02", 13), ("ディスコポップ。「イルカのような」アドリブ", 14)],
        [("7", 14), ("In my lotion", 15), ("Glow Up 2025.02", 13), ("「プルースト効果」を歌詞にしたジャージークラブ", 14)],
        [("8", 14), ("Cotton Candy", 15), ("Glow Up 2025.02", 13), ("Dirty Loopsが参加した、高音の聴かせどころ", 14)],
        [("9", 14), ("Mood", 15), ("Dearest 2025.07", 13), ("雨のなかで過去の自分に会う、夢幻のR&B", 14)],
        [("10", 14), ("Love Echo", 15), ("lip bomb 2025.11", 13), ("IZMが「アルバムのハイライト」と評した曲", 14)],
        [("11", 14), ("Hello XO", 15), ("lip bomb 2025.11", 13), ("レトロアーケードとハウスビートの自己肯定", 14)],
        [("12", 14), ("MVP", 15), ("lip bomb 2025.11", 13), ("R&B。後半のミナミのアドリブに注目", 14)],
    ]
    rows(d, 108, cols, data, rowh=35, hl=9)

    panel(d, [44, 574, 1156, 634], "#3a1b3a", border=None)
    d.text((68, 588), "IZM：「Love echoはアルバムのハイライト」「今年最も素晴らしい音楽の贈り物のひとつ」", font=f(17), fill="#f0d9ef")
    d.text((68, 612), "5人の声：リブとミナミが前に出て、メイ・ゼナ・ウォニがハーモニーとプレコーラスを支える。", font=f(14), fill="#d6bfd9")
    save_jpg(im, "rescene-bside-table")


# ============================================================ 5篇: 1000日から次の1000日へ
def p5_hero():
    im = base_dark("#0d1a14", "#24402f")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=GOLD)
    chip(d, 58, 34, "2026.12.20 ・ デビュー1000日 → 2027", size=17, pad=15,
         fill="#1b2c22", fg="#e8d7a8", border="#5c6f52")
    txt(d, (58, 78), "1000日から、次の1000日へ。", 46, "#ffffff")
    txt(d, (58, 140), "逆走が作った2027年の予定表", 26, "#e2ecd9")

    cards = [("2027.01.09〜10", "ゴールデンディスク", "第41回 ／ ベトナム・ハノイ VEC\n1次ラインナップ", GOLD),
             ("2027.01.16", "D AWARDS 2027", "仁川・南洞体育館\nレッドカーペット16:00", PINK),
             ("2027.02.19〜21", "初単独コンサート", "オリンピックホール\n＋大田・光州・釜山", MINT),
             ("2027.04.20〜22", "JUST MAKEUP in TOKYO", "東京・有明GYM-EX\n公式広報大使", BLUE)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 194, x + 254, 376], "#182a20", border="#4d6350")
        d.text((x + 18, 208), top, font=f(19), fill=color)
        lines = wrap(d, name, f(19), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 244 + i * 25), ln, font=f(19), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 306 + i * 21), ln, font=f(14), fill="#a9bda9")
        x += 272

    panel(d, [58, 394, 1156, 478], "#1a2c22", border="#5c6f52")
    d.text((82, 408), "初週 34,125 → 600,000枚（約18倍） ／ 音楽番組1位 0回 → 「With」5冠", font=f(19), fill="#e7f1e2")
    d.text((82, 442), "Melon 904位 → 1位 ／ ソウル3回 5分完売 → 大田・光州・釜山の追加公演", font=f(18), fill="#c7d9c3")

    d.text((58, 506), "12/27 13:00 2027シーズングリーティング ウィズミュー対面サイン会（当選40名・非公開）", font=f(18), fill="#ffffff")
    d.text((58, 544), "12/22 16:00 D AWARDS ベストグループ締切 ／ 12/25 23:59 MBCベストカップル締切", font=f(18), fill="#c5d8c8")
    d.text((58, 626), "※ 日時は各社発表にもとづきます。会場・日程は変更の場合があります。", font=f(14), fill="#8aa38c")
    save_jpg(im, "rescene-next1000-hero")


def p5_calendar():
    im = base_light("#fbfdf9", "#eaf1e6")
    d = ImageDraw.Draw(im)
    head(d, "2027年 リセンヌの予定表", "KST ／ 日本との時差は0分", fill="#26402f", sub_fill="#b4cdb8")
    cols = [(44, 100, "日付"), (160, 500, "予定"), (680, 480, "場所・備考")]
    data = [
        [("12/27 13:00", 15), ("2027シーズングリーティング サイン会（2026年）", 15), ("非公開・当選40名", 14)],
        [("01/09〜10", 15), ("第41回ゴールデンディスクアワード", 15), ("ハノイ VEC（1次ラインナップ）", 14)],
        [("01/16", 15), ("D AWARDS 2027", 15), ("仁川・南洞体育館 16:00／17:30", 14)],
        [("01/31 18:00", 15), ("MUSICNDRAMA 対面・映像通話サイン会", 15), ("『PULSE』発売記念", 14)],
        [("02/19〜21", 15), ("初単独コンサート [NOTES : BLOOMING]", 15), ("オリンピック公園 オリンピックホール", 14)],
        [("未定", 15), ("大田・光州・釜山 追加公演", 15), ("Coupang Playアプリ単独販売", 14)],
        [("04/20〜22", 15), ("JUST MAKEUP in TOKYO 2027", 15), ("東京・有明GYM-EX 公式広報大使", 14)],
    ]
    rows(d, 108, cols, data, rowh=46, hl=2)

    panel(d, [44, 474, 1156, 556], "#ffffff", border="#d5e0ec")
    d.text((68, 488), "1000日で伸びた数字", font=f(18), fill="#26402f")
    d.text((68, 520), "初週 34,125（2024）→ 600,000枚（PULSE） ／ 音楽番組1位 0回 → 「With」5冠 ／ Melon 904位 → 1位", font=f(16), fill="#22303f")

    panel(d, [44, 570, 1156, 640], "#26402f", border=None)
    d.text((68, 584), "年内の投票締切：D AWARDS 12/22 16:00・12/23 16:00 ／ MBCベストカップル 12/25 23:59", font=f(16), fill="#e7f1e2")
    d.text((68, 610), "HMA 2026 第1次 12/30 23:59 ／ Plus Chat RE:CAP 12/31 23:59", font=f(16), fill="#c7d9c3")
    save_jpg(im, "rescene-next1000-2027-calendar")


if __name__ == "__main__":
    p1_hero()
    p1_timeline()
    p2_hero()
    p2_timeline()
    p3_hero()
    p3_table()
    p4_hero()
    p4_table()
    p5_hero()
    p5_calendar()
