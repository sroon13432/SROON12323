#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 リセンヌ専用 日本語5篇 images, 1200x675 JPG (2 per post)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imgkit import (W, H, f, tw, wrap, grad, txt, chip, panel)
from PIL import Image, ImageDraw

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


# ============================================================ 1篇: カウモール初回
def p1_hero():
    im = base_dark("#0c1220", "#22304a")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=BLUE)
    chip(d, 58, 34, "ENA ・ Disney+ 2026.12.18 (FRI)", size=17, pad=15,
         fill="#1b2740", fg="#bcd6f5", border="#3f5877")
    txt(d, (58, 80), "カウモール、初回。", 54, "#ffffff")
    txt(d, (58, 148), "ウォニが座るのは「地方の人々の集まり」", 27, "#d6e6fa")

    panel(d, [58, 200, 570, 372], "#16223a", border="#39526f")
    d.text((80, 216), "20:30  ENA", font=f(34), fill=BLUE)
    d.text((80, 266), "本放送（毎週金曜）", font=f(19), fill="#c8dbf0")
    d.text((80, 306), "全12回・ゲスト約50人", font=f(18), fill="#8fa8c4")

    panel(d, [600, 200, 1156, 372], "#16223a", border="#39526f")
    d.text((622, 216), "21:50  Disney+", font=f(32), fill=MINT)
    d.text((622, 266), "同日配信（地域による）", font=f(19), fill="#c8dbf0")
    d.text((622, 306), "字幕・吹替は配信画面で確認", font=f(17), fill="#8fa8c4")

    names = [("エスクプス", "SEVENTEEN"), ("ホ・ソンテ", "俳優"), ("オーナー", "T1"), ("ウォニ", "RESCENE")]
    x = 58
    for nm, sub in names:
        panel(d, [x, 400, x + 258, 494], "#1a2942", border="#445f80")
        d.text((x + 18, 414), nm, font=f(23), fill="#ffffff")
        d.text((x + 18, 458), sub, font=f(15), fill="#93aecb")
        x += 272
    d.text((58, 520), "MC｜パニボトル × クェド", font=f(22), fill="#dbe8f7")
    d.text((58, 560), "12/18 11:00 ハントゥ・第1次投票開始 ／ 12/26 21:20 KBS芸能大賞", font=f(18), fill="#a9c2dc")
    d.text((58, 626), "※ 日時は各社発表にもとづきます。編成により変更の場合があります。", font=f(14), fill="#7d92ab")
    save_jpg(im, "rescene-cowmall-first-hero")


def p1_timeline():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "2026年12月18日（金）の時間割", "KST／日本との時差は0分")
    cols = [(44, 110, "時間"), (170, 560, "何があるか"), (740, 250, "場所"), (990, 160, "種別")]
    data = [
        [("11:00", 17), ("ハントゥミュージックアワード2026 第1次投票スタート", 16), ("フズファン他3アプリ", 15), ("投票", 16)],
        [("20:30", 17), ("『カウモール』初回（ウォニ出演）", 17), ("ENA", 16), ("テレビ", 16)],
        [("21:50", 17), ("『カウモール』初回の配信", 17), ("Disney+", 16), ("配信", 16)],
        [("23:59", 17), ("第1次投票の初日終了（期間は12/30まで）", 16), ("—", 15), ("投票", 16)],
    ]
    rows(d, 108, cols, data, rowh=52, hl=1)

    panel(d, [44, 350, 1156, 430], "#ffffff", border="#d5e0ec")
    d.text((68, 366), "前日（12/17）に公開されたもの", font=f(19), fill="#5a7695")
    d.text((68, 396), "17:03 IVEリズ × ミナミ「With」チャレンジ ／ 19:00 UPコノ2 EP.9（ゲストTUIDE）", font=f(17), fill="#22303f")

    panel(d, [44, 448, 1156, 560], "#eef4fb", border="#cfdceb")
    d.text((68, 462), "初回のテーマは「地方の人々の集まり」", font=f(21), fill="#1f3a5c")
    d.text((68, 500), "ウォニ（慶尚南道・巨済）／エスクプス／ホ・ソンテ／オーナー", font=f(18), fill="#2b3d52")
    d.text((68, 530), "共通点は「地方出身」の一点だけ。ジャンルは全員違います。", font=f(17), fill="#5d7389")

    d.text((44, 586), "12/26 21:20 には、ウォニとミナミがKBS芸能大賞の授賞者＋祝賀ステージへ。", font=f(19), fill="#22303f")
    d.text((44, 626), "※ ディズニープラスの地域ラインナップは各リージョンで確認してください。", font=f(14), fill="#7a8ea3")
    save_jpg(im, "rescene-dec18-timeline")


# ============================================================ 2篇: デビュー当日
def p2_hero():
    im = base_dark("#150f1c", "#3a1c30")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=PINK)
    chip(d, 58, 34, "2024.03.26 TUE ／ DEBUT DAY", size=17, pad=15,
         fill="#2a1830", fg="#f3c2dc", border="#6b4a80")
    txt(d, (58, 80), "デビューした日。", 54, "#ffffff")
    txt(d, (58, 148), "16:00 ショーケース ／ 18:00 発売 ／ 20:00 生配信", 25, "#f0d6e6")

    steps = [("16:00", "ショーケース", "2曲を初披露", PINK),
             ("18:00", "『Re:Scene』", "発売", "#f6e2b8"),
             ("20:00", "ファン向け", "TikTok・YouTube", LAV),
             ("3/29", "初の音楽番組", "ミュージックバンク", MINT)]
    x = 58
    for t, mid, val, color in steps:
        panel(d, [x, 206, x + 254, 372], "#1f1428", border="#5f446f")
        d.text((x + 20, 222), t, font=f(30), fill=color)
        d.text((x + 20, 272), mid, font=f(17), fill="#dccbe6")
        lines = wrap(d, val, f(16), 214)
        for i, ln in enumerate(lines):
            d.text((x + 20, 306 + i * 22), ln, font=f(16), fill="#b6a2c6")
        x += 272

    panel(d, [58, 396, 1156, 500], "#1c1326", border="#6b4a80")
    d.text((82, 412), "初めて公開されたのは「YoYo」と「UhUh」。2曲で約7分。", font=f(20), fill=PINK)
    d.text((82, 450), "「UhUh」の振付には、香水を吹きかける動作が入っています。", font=f(19), fill="#eadff2")
    d.text((82, 478), "香りという見えないものを、手の動きで見せる設計です。", font=f(18), fill="#bda9cc")

    d.text((58, 528), "会場｜ソウル広津区 YES24ライブホール", font=f(21), fill="#ffffff")
    d.text((58, 566), "ロールモデル｜ウォニ・ゼナ＝ジェニー ／ ミナミ＝チョンハ ／ リブ＝IU ／ メイ＝イ・ヒョリ", font=f(17), fill="#c5b0d4")
    d.text((58, 626), "※ 当時の報道（2024年3月26日）にもとづきます。", font=f(14), fill="#8b7699")
    save_jpg(im, "rescene-debut-day-hero")


def p2_week():
    im = base_light("#fffbfd", "#f2e8f0")
    d = ImageDraw.Draw(im)
    head(d, "デビュー週から2作目まで", "2024年のリリースと舞台", fill="#3a1c30", sub_fill="#e0bfd0")
    cols = [(44, 150, "日付"), (210, 470, "出来事"), (700, 240, "曲"), (950, 200, "種別")]
    data = [
        [("3/26 火", 17), ("デビューショーケース・『Re:Scene』発売", 16), ("YoYo／UhUh", 16), ("発表", 16)],
        [("3/29 金", 17), ("KBS2『ミュージックバンク』初舞台", 16), ("UhUh", 16), ("音楽番組", 16)],
        [("5/23 木", 17), ("Mnet『エムカウントダウン』EP.844", 16), ("YoYo", 16), ("音楽番組", 16)],
        [("5/26 日", 17), ("SBS『人気歌謡』", 16), ("YoYo", 16), ("音楽番組", 16)],
        [("8/27 火", 17), ("2作目『SCENEDROME』発売", 16), ("LOVE ATTACK", 16), ("発表", 16)],
    ]
    rows(d, 108, cols, data, rowh=54, hl=1)

    panel(d, [44, 428, 1156, 518], "#ffffff", border="#e2d3de")
    d.text((68, 442), "タイトル曲 → 少し遅れて別の曲 → 次の作品。", font=f(21), fill="#3a1c30")
    d.text((68, 480), "限られた出演枠を、3か月単位で配分した形です。", font=f(18), fill="#4a3b45")

    panel(d, [44, 538, 1156, 624], "#3a1c30", border=None)
    d.text((68, 552), "2024年の終わりには、6作品が並んでいました。", font=f(21), fill="#f6dce8")
    d.text((68, 590), "数字より先に、名前を覚えてもらうための1年。", font=f(18), fill="#d9bfcd")
    save_jpg(im, "rescene-debut-week-chart")


# ============================================================ 3篇: 応募・投票ガイド
def p3_hero():
    im = base_dark("#0c1520", "#173a34")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=MINT)
    chip(d, 58, 34, "DEADLINE GUIDE ／ 2026.12.18 START", size=17, pad=15,
         fill="#123028", fg="#b6efd8", border="#356b5c")
    txt(d, (58, 80), "12月の締切は、4つ。", 52, "#ffffff")
    txt(d, (58, 146), "18日から動き出す応募と投票", 26, "#cfeede")

    cards = [("12/30", "23:59", "HMA 第1次投票", "3アプリ・無料", GOLD),
             ("12/31", "23:59", "RE:CAP 特典アルバム", "同アルバム5枚で全種", MINT),
             ("12/27", "20:00", "聖水ポップアップ", "予約不要", PINK),
             ("12/20", "—", "デビュー1000日", "新沙駅 電光板", BLUE)]
    x = 58
    for day, tm, name, sub, color in cards:
        panel(d, [x, 200, x + 254, 404], "#102a26", border="#356b5c")
        d.text((x + 20, 214), day, font=f(38), fill=color)
        d.text((x + 20, 268), tm, font=f(16), fill="#9dc4b7")
        lines = wrap(d, name, f(17), 214)
        for i, ln in enumerate(lines):
            d.text((x + 20, 302 + i * 22), ln, font=f(17), fill="#e6f3ee")
        d.text((x + 20, 360), sub, font=f(15), fill="#8fb3a7")
        x += 272

    d.text((58, 430), "投票は無料、アルバムは1回だけ、ポップアップは現地、広告は見るだけ。", font=f(21), fill="#ffffff")
    y = 480
    for label, value in [("HMA 第1次", "12/18 11:00 → 12/30 23:59（反映40%）"),
                         ("RE:CAP", "12/17 15:00 → 12/31 23:59（RESCENE SHOPのみ）"),
                         ("ポップアップ", "12/17 → 12/27 10:00〜20:00 聖水"),
                         ("1000日", "12/20 → 1/2 新沙駅B13／1/19 タクシーシェルター")]:
        d.text((58, y), label, font=f(17), fill=MINT)
        d.text((220, y), value, font=f(17), fill="#d6e9e3")
        y += 34
    d.text((58, 632), "※ 時刻はすべてKST。日本との時差はありません。", font=f(14), fill="#83a79b")
    save_jpg(im, "rescene-dec-events-hero")


def p3_prices():
    im = base_light("#fbfdfc", "#e8f1ed")
    d = ImageDraw.Draw(im)
    head(d, "聖水ポップアップ 確定価格", "2026.12.17〜27／10:00〜20:00／城東区ヨンムジャンギル73", fill="#173a34", sub_fill="#a9cdc1")
    cols = [(44, 420, "商品"), (480, 260, "価格"), (760, 260, "定価"), (1040, 110, "差")]
    data = [
        [("オードパルファン 10mL", 18), ("50,000ウォン", 18), ("55,000ウォン", 18), ("-5,000", 17)],
        [("オードパルファン 50mL", 18), ("138,000ウォン", 18), ("168,000ウォン", 18), ("-30,000", 17)],
        [("4種セット", 18), ("200,000ウォン", 18), ("228,000ウォン", 18), ("-28,000", 17)],
        [("ディスカバリーセット", 18), ("23,000ウォン", 18), ("—", 18), ("—", 17)],
        [("ハンドクリーム", 18), ("24,000ウォン", 18), ("35,000ウォン", 18), ("-11,000", 17)],
    ]
    rows(d, 118, cols, data, rowh=54, hl=2)

    panel(d, [44, 440, 1156, 528], "#ffffff", border="#d6e4de")
    d.text((68, 454), "予約は不要。混雑時は現場で人数と動線が調整されます。", font=f(19), fill="#26443c")
    d.text((68, 488), "会場限定の手書きメッセージは、在庫がなくなり次第終了。", font=f(18), fill="#4a635b")

    panel(d, [44, 548, 1156, 630], "#173a34", border=None)
    d.text((68, 562), "オンライン販売は、ポップアップ終了後に再開予定。", font=f(19), fill="#c8e8dc")
    d.text((68, 596), "公式モールは現在、対象商品が品切れ表示です。", font=f(17), fill="#9cc5b7")
    save_jpg(im, "rescene-popup-price-card")


# ============================================================ 4篇: ミナミのギャル
def p4_hero():
    im = base_dark("#1a1020", "#3a1b3a")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=LAV)
    chip(d, 58, 34, "MINAMI ／ GAL STORY 2026", size=17, pad=15,
         fill="#2a1830", fg="#dcc6f5", border="#6b4a80")
    txt(d, (58, 80), "1,160万回の、ギャル。", 52, "#ffffff")
    txt(d, (58, 146), "日本で生まれたコードが、韓国で完成して戻ってきた", 24, "#e4d3f2")

    panel(d, [58, 202, 560, 372], "#241733", border="#6b4a80")
    d.text((80, 218), "2026年4月", font=f(20), fill="#c6aede")
    d.text((80, 250), "ルカルカ★ナイトフィーバー", font=f(21), fill="#ffffff")
    d.text((80, 282), "キューティーハニー", font=f(21), fill="#ffffff")
    d.text((80, 314), "ミスター（KARA）", font=f(21), fill="#ffffff")
    d.text((80, 344), "ウォニの個人チャンネルに公開", font=f(15), fill="#a993bd")

    panel(d, [588, 202, 1156, 372], "#241733", border="#6b4a80")
    d.text((610, 218), "数字", font=f(20), fill="#c6aede")
    d.text((610, 250), "1,160万回", font=f(40), fill=LAV)
    d.text((610, 306), "2026年12月2日時点（公開から8か月）", font=f(15), fill="#a993bd")
    d.text((610, 334), "「ヤホー」動画は1,300万回超", font=f(16), fill="#e6d5f3")

    d.text((58, 404), "9月の告白｜「日本では経験がなかった。韓国で始めた」", font=f(21), fill="#ffffff")
    d.text((58, 444), "日本の友達には「頭おかしいの？」と言われた。", font=f(18), fill="#dccbe6")
    d.text((58, 476), "それでもやった理由は、「これでもやらないと目立たない」だった。", font=f(18), fill="#c3b0cf")
    d.text((58, 520), "アイラインの書き方は、母が教えてくれた。", font=f(20), fill=PINK)
    d.text((58, 566), "12/17｜元祖ギャルサンのパク・ソンホが「連絡を待っている」", font=f(17), fill="#bda9cc")
    d.text((58, 626), "※ 再生回数・発言は各社報道にもとづきます。", font=f(14), fill="#8b7699")
    save_jpg(im, "rescene-minami-gyaru-hero")


def p4_timeline():
    im = base_light("#fdfaff", "#efe6f7")
    d = ImageDraw.Draw(im)
    head(d, "広がった順番", "2024年のデビューから2026年12月まで", fill="#3a1b3a", sub_fill="#dcc0e4")
    cols = [(44, 180, "時期"), (230, 620, "出来事"), (870, 280, "場所・媒体")]
    data = [
        [("2024/03/26", 16), ("リセンヌとしてデビュー。唯一の日本人メンバー", 16), ("ショーケース", 15)],
        [("2026/04", 16), ("ギャルの3曲メドレー動画を公開", 16), ("ウォニのYouTube", 15)],
        [("2026/09/16", 16), ("『ラジオスター』で日本での反応と理由を告白", 16), ("MBC", 15)],
        [("2026/12/02", 16), ("動画が1,160万回を超えたと報道", 16), ("韓国メディア", 15)],
        [("2026/12/17", 16), ("パク・ソンホが「連絡を待っている」と動画で言及", 16), ("YouTube", 15)],
        [("2026/12/29", 16), ("『MBC放送芸能大賞』のMC（3人進行）", 16), ("MBC 20:50", 15)],
    ]
    rows(d, 108, cols, data, rowh=52, hl=1)

    panel(d, [44, 470, 1156, 560], "#ffffff", border="#e0d0ea")
    d.text((68, 484), "「B級の企画を成立させるには、S級の実力が要る」", font=f(21), fill="#3a1b3a")
    d.text((68, 522), "韓国のコミュニティで最も多かった評価は、ネタではなく歌と言語力への感心でした。", font=f(17), fill="#4d3d55")

    panel(d, [44, 578, 1156, 644], "#3a1b3a", border=None)
    d.text((68, 594), "12月29日｜外国籍メンバーとして初の地上波年末芸能大賞MCへ。", font=f(19), fill="#f0d9ef")
    save_jpg(im, "rescene-minami-timeline")


# ============================================================ 5篇: リマインの応援
def p5_hero():
    im = base_dark("#101a14", "#26402f")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=GOLD)
    chip(d, 58, 34, "REMINE ／ HOW TO SUPPORT", size=17, pad=15,
         fill="#1b2c22", fg="#e8d7a8", border="#5c6f52")
    txt(d, (58, 80), "応援は、「動かす」に寄っている。", 44, "#ffffff")
    txt(d, (58, 140), "2026年のリマインが選んだ4つの形", 25, "#e2ecd9")

    cards = [("30トン", "米の寄付", "1,000世帯へ10kgずつ", MINT),
             ("267.92%", "誕生日広告", "合井駅 約15日間", PINK),
             ("3アプリ", "投票", "1:1:1で合算", BLUE),
             ("香り", "ペンライトV2", "固体香水つき", GOLD)]
    x = 58
    for big, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 372], "#182a20", border="#4d6350")
        d.text((x + 20, 214), big, font=f(36), fill=color)
        d.text((x + 20, 272), name, font=f(20), fill="#eef5ea")
        lines = wrap(d, sub, f(15), 214)
        for i, ln in enumerate(lines):
            d.text((x + 20, 310 + i * 21), ln, font=f(15), fill="#a9bda9")
        x += 272

    d.text((58, 398), "物ではなく、行動に金を使う年でした。", font=f(23), fill="#ffffff")
    y = 448
    for label, value in [("寄付", "ロイヤルクイーン30トン（1次10トン・約8,300万ウォン相当）"),
                         ("広告", "ジェナ267.92% ／ ミナミ259.82%（合井駅）"),
                         ("広告", "1000日 新沙駅B13（12/20〜1/2）・タクシーシェルター（〜1/19）"),
                         ("参加", "投票・チャレンジ・視聴応募は無料で参加できる")]:
        d.text((58, y), label, font=f(17), fill=GOLD)
        d.text((140, y), value, font=f(17), fill="#dfe9d8")
        y += 36
    d.text((58, 632), "※ 数値は各社報道・公式告知にもとづきます。", font=f(14), fill="#8aa38c")
    save_jpg(im, "rescene-remine-support-hero")


def p5_table():
    im = base_light("#fbfdf9", "#eaf1e6")
    d = ImageDraw.Draw(im)
    head(d, "4つを、条件で比べる", "費用・手間・残るもので選ぶ", fill="#26402f", sub_fill="#b4cdb8")
    cols = [(44, 200, "形"), (250, 320, "費用"), (580, 300, "手間"), (890, 260, "残るもの")]
    data = [
        [("寄付", 18), ("企業キャンペーン", 16), ("なし（発表を見る）", 16), ("1,000世帯の米", 16)],
        [("広告", 18), ("プラットフォーム支援金", 16), ("達成率を見守る", 16), ("駅の記録・写真", 16)],
        [("投票", 18), ("無料（コイン収集）", 16), ("毎日3アプリ", 16), ("順位と受賞", 16)],
        [("道具", 18), ("ペンライト・アルバム", 16), ("購入と発送待ち", 16), ("手元に残る", 16)],
    ]
    rows(d, 118, cols, data, rowh=56, hl=2)

    panel(d, [44, 400, 1156, 490], "#ffffff", border="#d7e4d5")
    d.text((68, 414), "最初に選ぶなら、投票と道具の2つで足ります。", font=f(20), fill="#26402f")
    d.text((68, 448), "広告と寄付は、ファンダム全体の動きとして追いかける形になります。", font=f(17), fill="#4e6350")

    panel(d, [44, 512, 1156, 600], "#26402f", border=None)
    d.text((68, 526), "毎日やることは、1つに決める。", font=f(21), fill="#e7f1e2")
    d.text((68, 562), "お金を使うのは、締切がはっきりしているものだけにする。", font=f(18), fill="#b9cfba")

    d.text((44, 620), "※ 無料の応援は、投票・チャレンジ・視聴応募・コメントイベントなど。", font=f(15), fill="#6f8570")
    save_jpg(im, "rescene-remine-support-table")


if __name__ == "__main__":
    p1_hero()
    p1_timeline()
    p2_hero()
    p2_week()
    p3_hero()
    p3_prices()
    p4_hero()
    p4_timeline()
    p5_hero()
    p5_table()
