#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 リセンヌ専用 日本語5篇 images, 1200x675 JPG (2 per post)."""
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
        if hl is not None and i in hl:
            d.rectangle([cols[0][0] - 12, y, W - 36, y + rowh - 4], fill=hl_fill)
        for (x, w, _), cell in zip(cols, row):
            d.text((x, y + 9), cell[0], font=f(cell[1] if len(cell) > 1 else 18),
                   fill=cell[2] if len(cell) > 2 else "#22303f")
        d.line([(cols[0][0], y + rowh - 6), (W - 44, y + rowh - 6)], fill="#e2e9f1", width=1)
        y += rowh
    return y


# ============================================================ 1篇: 12月21日最新まとめ
def p1_hero():
    im = base_dark("#0c1220", "#1d3550")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=BLUE)
    chip(d, 58, 34, "2026.12.21 MON ・ リセンヌ最新まとめ", size=17, pad=15,
         fill="#1b2740", fg="#bcd6f5", border="#3f5877")
    txt(d, (58, 78), "12月21日、3つのニュース。", 50, "#ffffff")
    txt(d, (58, 144), "ウォニ個人チャンネル長期休止 ／ PULSE アルバムライブ ／ 個人ブランド評判 全員TOP16", 20, "#d6e6fa")

    cards = [("12/20 ・ 個人YouTube", "アン・ウォン・ジャル・ブ", "長期休止を発表\n登録者249万人・動画127本\n再開は2027年2〜3月ごろ", GOLD),
             ("12/20 ・ 公式YouTube", "『PULSE』Album Live", "17分19秒・5曲\n公開半日で31万回\nFinest Thing → With", BLUE),
             ("12/20 ・ 発表", "個人ブランド評判", "ウォニ1位・ミナミ3位\nリブ5位・ゼナ8位\nメイ16位", PINK),
             ("12/22〜31", "年末ステージ", "22日 リムジンサービス\n24日 SBS歌謡大祭典\n29日 MBC放送芸能大賞", MINT)]
    x = 58
    for ci, (top, name, sub, color) in enumerate(cards):
        panel(d, [x, 196, x + 254, 400], "#16223a", border="#39526f")
        d.text((x + 18, 210), top, font=f(17), fill=color)
        nsz = 16 if ci == 0 else 19
        lines = wrap(d, name, f(nsz), 218)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 25), ln, font=f(nsz), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 316 + i * 22), ln, font=f(14), fill="#9db4cf")
        x += 272

    panel(d, [58, 418, 1156, 510], "#1a2942", border="#445f80")
    d.text((82, 432), "ウォニ：「映像が毎週出てほしいのに、それができない」「もっと頑張るために、少し休む時間が必要」", font=f(16), fill="#dbe8f7")
    d.text((82, 466), "チャンネル側の固定コメント：Solfa、The Muze、メンバーが一緒に決めた長期休止。1月も撮影は難しく、2〜3月ごろに再開見込み", font=f(15), fill="#a9c2dc")

    d.text((58, 534), "12/19の「'95ソウル歌謡祭」2部でミナミが最高人気スター賞 ／ ウォニは感冒・発熱で療養中", font=f(18), fill="#ffffff")
    d.text((58, 574), "12/22 18:00『リムジンサービス』EP.248（ミナミ×キム・チェウォン） ／ 12/23 CUホットパン3種", font=f(18), fill="#c5d8ee")
    d.text((58, 628), "※ 日時は各社発表にもとづきます。編成により変更の場合があります。", font=f(14), fill="#7d92ab")
    save_jpg(im, "rescene-dec21-news-hero")


def p1_chart():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "12月 個人ブランド評判｜リセンヌ全員TOP16", "韓国企業評判研究所・2026.11.20〜12.20／ガールズグループ個人740人・約1億1,164万件")
    cols = [(44, 90, "順位"), (148, 380, "名前"), (540, 300, "ブランド評判指数"), (860, 300, "メモ")]
    data = [
        [("1位", 17, "#b06a00"), ("ウォニ（リセンヌ）", 18, "#142132"), ("4,984,360", 18, "#142132"), ("肯定95.64%", 16)],
        [("2位", 16), ("チャン・ウォニョン（IVE）", 16), ("4,465,024", 16), ("前月比 -24.00%", 15)],
        [("3位", 17, "#b06a00"), ("ミナミ（リセンヌ）", 18, "#142132"), ("3,693,963", 18, "#142132"), ("前月比 -7.09%", 15)],
        [("4位", 16), ("カリナ（aespa）", 16), ("3,129,609", 16), ("", 14)],
        [("5位", 17, "#b06a00"), ("リブ（リセンヌ）", 18, "#142132"), ("3,107,355", 18, "#142132"), ("前月比 -22.45%", 15)],
        [("8位", 17, "#b06a00"), ("ゼナ（リセンヌ）", 18, "#142132"), ("約263万6,000", 17, "#142132"), ("TOP10に4人目", 15)],
        [("16位", 17, "#b06a00"), ("メイ（リセンヌ）", 18, "#142132"), ("約209万5,000", 17, "#142132"), ("全員TOP16入り", 15)],
    ]
    rows(d, 112, cols, data, rowh=50, hl=[0, 2, 4, 5, 6], hl_fill="#eaf2fc")

    panel(d, [44, 512, 1156, 650], "#142132", border=None)
    d.text((68, 526), "ウォニのキーワード：リマイン ／ アン・ウォン・ジャル・ブ ／ ウォニのお弁当", font=f(18), fill="#e6eefb")
    d.text((68, 560), "全体のビッグデータは前月比16.27%減。それでもTOP10に4人、TOP16に5人全員が入りました。", font=f(17), fill="#c5d8ee")
    d.text((68, 596), "次：12/22 18:00 リムジンサービス EP.248 ／ 12/23 CUホットパン3種 ／ 12/24 16:30 SBS歌謡大祭典30th", font=f(16), fill="#9db4cf")
    save_jpg(im, "rescene-dec21-brand-top16")


# ============================================================ 2篇: 2024年12月7日 日本デビュー
def p2_hero():
    im = base_dark("#1a1216", "#3a2a2a")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=PINK)
    chip(d, 58, 34, "2024.12.07 SAT ・ 日本デビュー公演", size=17, pad=15,
         fill="#2a1c22", fg="#f3c2dc", border="#6b4a5e")
    txt(d, (58, 78), "2024年12月7日、東京タワー。", 48, "#ffffff")
    txt(d, (58, 144), "9曲、うち2曲は日本語バージョン ／ ミナミ「ドライフラワー」・全員「Lemon」", 20, "#f0d6e6")

    cards = [("会場", "RED° TOKYO TOWER 5F", "SKY STUDIUM\n1部13:00・2部17:00\n全席スタンディング", PINK),
             ("9曲", "セットリスト", "YoYo(JP)・UhUh(JP)\nLOVE ATTACK ほか\nカバー2曲", BLUE),
             ("7,700円", "チケット", "デジタルトレカ1枚\n（全5種ランダム）\n終演後お見送り会", GOLD),
             ("翌日 12/8", "NHKラジオ出演", "日本活動がスタート\n2026年は国立競技場\n2027年 TOKYO広報大使", MINT)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 396], "#241a20", border="#5f4458")
        d.text((x + 18, 210), top, font=f(17), fill=color)
        lines = wrap(d, name, f(17), 222)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 24), ln, font=f(17), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 312 + i * 21), ln, font=f(14), fill="#b9a2ad")
        x += 272

    panel(d, [58, 414, 1156, 508], "#291e24", border="#6b4a5e")
    d.text((82, 428), "東京タワー主催の公演をK-POPアイドルが行うのは初と事務所が発表 ／ 来場者全員にお見送り会", font=f(16), fill="#f3e3ec")
    d.text((82, 462), "日本語版「YoYo」2024.08.16 → 渋谷109ポップアップ10/11〜20 → 「UhUh」日本語版12/4 → 12/7 東京タワー", font=f(15), fill="#cdb4c0")

    d.text((58, 530), "9曲：YoYo(JP)／Counting Star／LOVE ATTACK／Pinball／New World／UhUh(JP)／ドライフラワー／Lucky you／Lemon", font=f(16), fill="#ffffff")
    d.text((58, 570), "日本デビューは「初公演」であり「待っていた人に届ける日」でした。", font=f(19), fill="#f4cfe2")
    d.text((58, 628), "※ 曲順はファンの記録によるもの。公式セットリストとは異なる場合があります。", font=f(14), fill="#96808a")
    save_jpg(im, "rescene-jpdebut-2024-hero")


def p2_timeline():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "東京タワーから2年｜日本での歩み", "2024年12月7日の日本デビュー前後と、その後の日本での接点")
    cols = [(44, 150, "日付"), (210, 420, "出来事"), (650, 500, "メモ")]
    data = [
        [("2024.08.16", 15), ("「YoYo（Japanese Version）」日本初シングル", 16), ("デビュー5か月で日本語版を配信", 14)],
        [("2024.10.11〜20", 15), ("渋谷109百貨店ポップアップ／コンビニとフォトカードコラボ", 15), ("10/12 メンバーが現地訪問", 14)],
        [("2024.12.04", 15), ("「UhUh（Japanese Version）」配信", 16), ("日本語版は2曲に", 14)],
        [("2024.12.07", 15), ("東京タワー公演（9曲・お見送り会）", 16), ("RED° TOKYO TOWER 5F SKY STUDIUM", 14)],
        [("2024.12.08", 15), ("NHKラジオ出演／K-POPトーク収録", 16), ("日本活動が本格スタート", 14)],
        [("2026.01.21", 15), ("「Pinball（Japanese Version）」配信", 16), ("日本語版は3曲に", 14)],
        [("2026.12.13", 15), ("東京・国立競技場「ミュージックバンク イン ジャパン」", 15), ("ウォニ・ミナミ「晩餐歌」", 14)],
        [("2027.04.20〜22", 15), ("「JUST MAKEUP in TOKYO 2027」公式広報大使", 15), ("東京・有明GYM-EX", 14)],
    ]
    rows(d, 112, cols, data, rowh=54, hl=[3], hl_fill="#fdeef5")

    panel(d, [44, 590, 1156, 650], "#142132", border=None)
    d.text((68, 606), "初めての公式イベントは、日本語版2曲と日本のヒット曲2曲のカバーから始まりました。", font=f(17), fill="#e6eefb")
    save_jpg(im, "rescene-jpdebut-2024-timeline")


# ============================================================ 3篇: 年末ステージ直前ガイド
def p3_hero():
    im = base_dark("#0e1a19", "#1f3b36")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=MINT)
    chip(d, 58, 34, "2026.12.22−31 ・ 年末ステージ直前ガイド", size=17, pad=15,
         fill="#16302c", fg="#bfeee1", border="#3f6b62")
    txt(d, (58, 78), "年末ステージ、直前ガイド。", 50, "#ffffff")
    txt(d, (58, 144), "12/22 リムジンサービス ／ 12/23 CUホットパン ／ 12/24 SBS歌謡大祭典30th", 20, "#d3efe8")

    cards = [("12/22 18:00", "リムジンサービス EP.248", "ミナミ×キム・チェウォン\nBambi デュエット\nKBS Kpop YouTube", GOLD),
             ("12/23 発売", "CU ホットパン3種", "ヤホパン／ピリ辛ソーセージ\nタルグマ小豆\nしおり30種つき", MINT),
             ("12/24 16:30", "SBS歌謡大祭典30th", "DAY1・スペシャル2種\n先輩後輩コラボ\n30周年名曲オマージュ", BLUE),
             ("12/26〜31", "年末の舞台", "KBS芸能大賞 26日\nMBC放送芸能大賞 29日\nMBC歌謡大祭典 31日", PINK)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 398], "#142c29", border="#356159")
        d.text((x + 18, 210), top, font=f(17), fill=color)
        lines = wrap(d, name, f(18), 220)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 24), ln, font=f(18), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 302 + i * 21), ln, font=f(14), fill="#a8cdc6")
        x += 272

    panel(d, [58, 416, 1156, 508], "#16302d", border="#356159")
    d.text((82, 430), "SBS歌謡大祭典30th：12月24日16:30〜19:50（SBS TV）／日本はU-NEXT独占 ／ レッドカーペット24日13:30", font=f(16), fill="#d9f0ea")
    d.text((82, 464), "KBS芸能大賞 12/26 21:20 ／ MBC放送芸能大賞 12/29 20:50（ミナミMC） ／ MBC歌謡大祭典 12/31 20:50", font=f(15), fill="#a6ccc5")

    d.text((58, 530), "CU：パン680万個＋お弁当120万個＝800万個突破。ホットパン3種に続き、12/29 三角キンパ6種、1/21 スナック5種", font=f(16), fill="#ffffff")
    d.text((58, 570), "しおりは全部で190種（ホットパン30・キンパ80・スナック80）。サイン入りポラロイドなどのイベントも予定", font=f(16), fill="#c5e2db")
    d.text((58, 628), "※ 日程・放送時間は各社発表にもとづきます。直前の公式告知で確認を。", font=f(14), fill="#7da69e")
    save_jpg(im, "rescene-yearend-guide-hero")


def p3_calendar():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "12月22日〜31日 リセンヌの年末日程", "KST／日本との時差は0分")
    cols = [(44, 100, "日付"), (148, 70, "時刻"), (228, 600, "内容"), (840, 320, "場所・媒体")]
    data = [
        [("12/22 火", 15), ("18:00", 15), ("KBS Kpop『リムジンサービス』EP.248（ミナミ×キム・チェウォン）", 15), ("KBS Kpop YouTube", 14)],
        [("12/23 水", 15), ("発売", 15), ("CU「BAKE405 リセンヌ ホットパン」3種・しおり30種", 15), ("CU", 14)],
        [("12/24 木", 15), ("16:30", 15), ("SBS『2026歌謡大祭典30th』DAY1（スペシャルステージ2種）", 15), ("一山KINTEX／SBS TV", 14)],
        [("12/25 金", 15), ("23:59", 15), ("MBC放送芸能大賞 ベストカップル賞 投票締切", 15), ("MBC公式・M Ground", 14)],
        [("12/26 土", 15), ("21:20", 15), ("KBS『2026芸能大賞』（ウォニ・ミナミ授賞者＋40周年祝賀）", 15), ("KBSホール／KBS 2TV", 14)],
        [("12/27 日", 15), ("13:00", 15), ("2027シーズングリーティング 対面ファンサイン会（当選40人）", 15), ("非公開", 14)],
        [("12/29 火", 15), ("20:50", 15), ("MBC『2026放送芸能大賞』（ミナミMC）／CU三角キンパ6種", 15), ("MBC／CU", 14)],
        [("12/30 水", 15), ("20:30", 15), ("KBS2『ミュージックバンク グローバルフェスティバル in ジャパン』", 15), ("KBS 2TV・Wavve", 14)],
        [("12/31 木", 15), ("20:50", 15), ("MBC『2026歌謡大祭典：シャラウト』", 15), ("MBC", 14)],
    ]
    rows(d, 108, cols, data, rowh=46, hl=[2], hl_fill="#eaf7f2")

    panel(d, [44, 560, 1156, 646], "#142132", border=None)
    d.text((68, 574), "日本から：SBS歌謡大祭典30th＝U-NEXT独占 ／ KBS芸能大賞＝KBS World 21:00〜翌2:10予定 ／ 12/30放送＝Wavve", font=f(16), fill="#e6eefb")
    d.text((68, 606), "2027年：1/9〜10 ゴールデンディスク（ハノイ）／1/16 D AWARDS（仁川）／1/21 CUスナック／2/19〜21 初単独コンサート", font=f(15), fill="#9db4cf")
    save_jpg(im, "rescene-yearend-guide-calendar")


# ============================================================ 4篇: 5人の2026年
def p4_hero():
    im = base_dark("#161226", "#2c254c")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=LAV)
    chip(d, 58, 34, "2026 ・ リセンヌ5人の新しい仕事", size=17, pad=15,
         fill="#231c3a", fg="#ddd1fb", border="#574a86")
    txt(d, (58, 78), "5人が初めて手にした、2026年。", 48, "#ffffff")
    txt(d, (58, 144), "ウォニ ／ リブ ／ ミナミ ／ メイ ／ ゼナ — 外の仕事と、5人の舞台へ", 21, "#d8ccf5")

    members = [("ウォニ", "個人YouTube 249万人", "巨済 広報大使・名誉市民\nENA『カウモール』\nKODAF 広告賞 銅賞", GOLD),
               ("リブ", "映画 OST", "『私たちは毎日毎日』\nCU キャラクター\n「リトとメト」", PINK),
               ("ミナミ", "初ソロOST・MC", "「Would You Try Loving Me」\nMBC 放送芸能大賞 MC\nロコ「タタ」フィーチャリング", BLUE),
               ("メイ", "『UPコノ2』MC", "シーズン2 MC\n個人ライブ「メラジオ」\nTXT テヒョンとチャレンジ", MINT),
               ("ゼナ", "『UPコノ2』MC", "「Love Again」コラボ\nハンスキン モデル\nラップ・ダンス", LAV)]
    x = 40
    cw = 216
    for name, top, sub, color in members:
        panel(d, [x, 196, x + cw, 428], "#211a36", border="#4b4070")
        d.text((x + 16, 210), name, font=f(26), fill=color)
        lines = wrap(d, top, f(16), cw - 30)
        for i, ln in enumerate(lines):
            d.text((x + 16, 252 + i * 22), ln, font=f(16), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 16, 318 + i * 22), ln, font=f(13), fill="#b4a8d4")
        x += cw + 12

    panel(d, [40, 444, 1160, 600], "#1d1733", border="#4b4070")
    d.text((64, 456), "5人でそろった場面", font=f(17), fill="#c3b4ee")
    d.text((64, 488), "12/13 東京・国立競技場 ミュージックバンク イン ジャパン ／ 12/20 デビュー1000日ライブ＆『PULSE』Album Live", font=f(16), fill="#e6defa")
    d.text((64, 524), "12/24 16:30 SBS『2026歌謡大祭典30th』DAY1（スペシャルステージ2種） ／ 2027.02.19〜21 初単独コンサート『NOTES : BLOOMING』", font=f(16), fill="#d6cbf2")
    d.text((64, 562), "外の仕事が増えた分だけ、5人で立つ舞台が答え合わせの場になりました。", font=f(17), fill="#ffffff")

    d.text((44, 622), "※ 2026年内の主な仕事・受賞にもとづきます。", font=f(14), fill="#8b7fb0")
    save_jpg(im, "rescene-members2026-hero")


def p4_chart():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "2026年、メンバー別の新しい仕事", "グループの外の仕事 → 5人の舞台へ")
    # left table
    cols = [(44, 90, "メンバー"), (144, 420, "2026年に初めて手にした仕事"), (580, 220, "代表する曲・場面")]
    data = [
        [("ウォニ", 17, "#6a4fd0"), ("個人YouTube／巨済広報大使・名誉市民／ENA『カウモール』", 14), ("UhUh・Finest Thing", 14)],
        [("リブ", 17, "#c9659b"), ("映画『私たちは毎日毎日』OST／CUキャラクター", 14), ("LOVE ATTACK", 14)],
        [("ミナミ", 17, "#3c7bc7"), ("初ソロOST／ロコ「タタ」／MBC放送芸能大賞MC", 14), ("白花繚乱・晩餐歌", 14)],
        [("メイ", 17, "#2f927c"), ("『UPコノ2』シーズン2 MC／個人ライブ「メラジオ」", 14), ("AngelBite", 14)],
        [("ゼナ", 17, "#7a63cc"), ("『UPコノ2』MC／「Love Again」／ハンスキン", 14), ("MEME・Love Again", 14)],
    ]
    rows(d, 112, cols, data, rowh=54, hl=[], hl_fill="#eef4fb")

    panel(d, [44, 420, 1156, 646], "#142132", border=None)
    d.text((68, 434), "5人でそろった場面｜2026年12月〜2027年2月", font=f(20), fill="#ffffff")
    lines = [
        "12月13日　東京・国立競技場「ミュージックバンク グローバルフェスティバル in ジャパン」",
        "12月20日　デビュー1000日記念YouTubeライブ「1000」／『PULSE』Album Live（5曲・17分19秒）",
        "12月24日　16:30 SBS『2026歌謡大祭典30th』DAY1（先輩後輩コラボ・30周年名曲オマージュ）",
        "12月29日　20:50 MBC『2026放送芸能大賞』（ミナミMC・ウォニ授賞者）",
        "2027年2月19日〜21日　初単独コンサート『NOTES : BLOOMING』（ソウル・オリンピックホール）",
    ]
    for i, ln in enumerate(lines):
        d.text((68, 470 + i * 28), ln, font=f(17), fill="#d6e6fa" if i < 4 else "#f2cf8a")
    d.text((68, 616), "外の仕事 → グループの舞台 → また外の仕事。2026年はその往復が続きました。", font=f(15), fill="#9db4cf")
    save_jpg(im, "rescene-members2026-chart")


# ============================================================ 5篇: 韓国が認めた言葉
def p5_hero():
    im = base_dark("#1c1210", "#3a2820")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=GOLD)
    chip(d, 58, 34, "2026 ・ 韓国が認めたリセンヌ", size=17, pad=15,
         fill="#33221c", fg="#f6d9b0", border="#73533f")
    txt(d, (58, 78), "外の人が語った、2026年。", 50, "#ffffff")
    txt(d, (58, 144), "ユ・ジェソク＆キム・ヒソン絶賛 ／ 元祖ギャルサン言及 ／ イ・ジヘ親子と共演", 20, "#f3dfc7")

    cards = [("12/19", "ユ・ジェソク「ウルッと」", "キム・ヒソン「とても幼いのに」\n'95ソウル歌謡祭 2部\nミナミ最高人気スター賞", GOLD),
             ("12/17", "元祖ギャルサン言及", "イ・ギョンギュ『ガッキョンギュ』\nパク・ソンホ\n「連絡待ち」と冗談", PINK),
             ("12/30", "イ・ジヘ親子と共演", "「Pretty Girl」\nSBS芸能大賞\n特別扱い論争も", BLUE),
             ("2026", "数字で見る韓国", "Google検索語 K-POP2位\nブランド評判 1位\nCU 800万個", MINT)]
    x = 58
    for top, name, sub, color in cards:
        panel(d, [x, 196, x + 254, 400], "#2b1e18", border="#634b3a")
        d.text((x + 18, 210), top, font=f(18), fill=color)
        lines = wrap(d, name, f(18), 220)
        for i, ln in enumerate(lines):
            d.text((x + 18, 246 + i * 24), ln, font=f(18), fill="#ffffff")
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 18, 316 + i * 22), ln, font=f(14), fill="#bda893")
        x += 272

    panel(d, [58, 418, 1156, 510], "#2e211b", border="#634b3a")
    d.text((82, 432), "11/21 MBC『全知的干渉視点』巨済出張（ユ・ヨンウ・イ・ソンミン同行） ／ 12/5〜6 AAA コ・ユンジョンとの再会・ドレスを手伝う", font=f(15), fill="#f3e3d4")
    d.text((82, 466), "12/7「Pretty Girl」チャレンジが芸能人に広がる ／ 12/13 ジョン・パクのキャロル ／ 12/29 チョン・ヒョンム・チャン・ドヨンとミナミMC", font=f(15), fill="#cbb49f")

    d.text((58, 534), "2026年を象徴するのは、リセンヌの曲ではなく「周りが口にした名前」でした。", font=f(19), fill="#ffffff")
    d.text((58, 574), "12/24 SBS歌謡大祭典 ／ 12/26 KBS芸能大賞 ／ 12/29 MBC放送芸能大賞 ／ 12/30 SBS芸能大賞 ／ 12/31 MBC歌謡大祭典", font=f(17), fill="#e2cdb6")
    d.text((58, 628), "※ 日時・出演は各社発表にもとづきます。", font=f(14), fill="#a38a74")
    save_jpg(im, "rescene-loved2026-hero")


def p5_timeline():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "2026年、韓国で記録したリセンヌ", "発表日・数字・証言で見る1年")
    cols = [(44, 120, "発表日"), (176, 360, "記録・証言"), (548, 330, "数字・内容"), (890, 260, "メモ")]
    data = [
        [("12/02", 15), ("YouTube「2026年年末決算」3冠", 15), ("人気トピック／最高人気クリエイター1位", 14), ("ウォニ個人チャンネル", 13)],
        [("12/03", 15), ("12月 広告モデルブランド評判 1位", 15), ("816万2,317点・肯定95.63%", 14), ("前月比 +103.73%", 13)],
        [("12/09", 15), ("Google「2026年の検索語」K-POP 2位", 15), ("1位ジェニ／3位リサ／4位BTS", 14), ("Google Korea", 13)],
        [("12/11", 15), ("Melon「2026年末決算」7チーム", 15), ("年末を代表するアーティスト", 14), ("12/22までスタンプ", 13)],
        [("12/13", 15), ("12月 ガールズグループブランド評判 1位", 15), ("885万4,510点・肯定94.50%", 14), ("2位IVEの2倍以上", 13)],
        [("12/16", 15), ("12月 アイドルグループ統合 評判 1位", 15), ("731万4,194点・肯定93.48%", 14), ("2位BTS・3位ATEEZ", 13)],
        [("12/17", 15), ("ニューシス 2026年芸能10大ニュース⑥", 15), ("「巨済ヤホ」症候群", 14), ("逆走904位→1位", 13)],
        [("12/19", 15), ("ユ・ジェソク・キム・ヒソンが絶賛", 15), ("「ウルッと」「とても幼いのに」", 14), ("'95ソウル歌謡祭", 13)],
        [("12/20", 15), ("12月 個人ブランド評判 全員TOP16", 15), ("ウォニ1位・ミナミ3位ほか", 14), ("TOP10に4人", 13)],
        [("12/20", 15), ("CU リセンヌパン・お弁当 800万個", 15), ("パン680万＋お弁当120万", 14), ("3か月で突破", 13)],
    ]
    rows(d, 108, cols, data, rowh=45, hl=[4, 8], hl_fill="#fff6e0")

    panel(d, [44, 600, 1156, 654], "#142132", border=None)
    d.text((68, 614), "数字も証言も同じ方向を指しています。2026年のリセンヌは、テレビ・生活・街の中で「名前で呼ばれる」グループになりました。", font=f(16), fill="#e6eefb")
    save_jpg(im, "rescene-loved2026-timeline")


if __name__ == "__main__":
    p1_hero()
    p1_chart()
    p2_hero()
    p2_timeline()
    p3_hero()
    p3_calendar()
    p4_hero()
    p4_chart()
    p5_hero()
    p5_timeline()
