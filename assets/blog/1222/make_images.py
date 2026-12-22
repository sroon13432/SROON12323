#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 リセンヌ専用 日本語5篇 images, 1200x675 JPG (2 per post)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imgkit import W, H, f, tw, wrap, grad, txt, chip, panel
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


def card_row(d, cards, y1=196, y2=400, fill="#16223a", border="#39526f",
             top_fill_color=None, sub_color="#9db4cf"):
    x = 58
    for ci, (top, name, sub, color) in enumerate(cards):
        panel(d, [x, y1, x + 254, y2], fill, border=border)
        d.text((x + 18, y1 + 14), top, font=f(16), fill=color)
        lines = wrap(d, name, f(18), 220)
        for i, ln in enumerate(lines[:2]):
            d.text((x + 18, y1 + 48 + i * 24), ln, font=f(18), fill="#ffffff")
        sublines = sub.split("\n")
        yy = y1 + 48 + min(2, len(lines)) * 24 + 12
        for i, ln in enumerate(sublines[:4]):
            d.text((x + 18, yy + i * 21), ln, font=f(13), fill=sub_color)
        x += 272


# ============================================================ 1篇: 12月22日最新まとめ
def p1_hero():
    im = base_dark("#0c1220", "#1d3550")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=BLUE)
    chip(d, 58, 30, "2026.12.22 TUE ・ リセンヌ最新まとめ", size=17, pad=15,
         fill="#1b2740", fg="#bcd6f5", border="#3f5877")
    txt(d, (58, 74), "12月22日、記録がそろった日。", 46, "#ffffff")
    txt(d, (58, 138), "韓国ギャラップ30代以下4位 ／ 時事ジャーナル「今年の芸能人」 ／ YouTube韓国4部門 ／ KTOPSTAR3週連続1位", 19, "#d6e6fa")

    cards = [("12/21 ・ 韓国ギャラップ", "30代以下 歌手4位", "11.9%・初のTOP10\n歌5位「LOVE ATTACK」\n4.7%", GOLD),
             ("12/21 ・ 時事ジャーナル", "今年の芸能人", "「巨済ヤホ！」から\nチャート1位へ\n「中小の奇跡」", PINK),
             ("12/1-2 ・ YouTube韓国", "4部門すべて", "人気トピック\nクリエイター1位（ウォニ）\n曲3位・ショート10位", BLUE),
             ("12/21 ・ KTOPSTAR", "ルーキー3週連続1位", "127回目\n2位はハデス\n12/14〜20の集計", MINT)]
    card_row(d, cards, y1=188, y2=392)

    panel(d, [58, 410, 1156, 504], "#1a2942", border="#445f80")
    d.text((82, 424), "30代以下の歌手：BTS 22.6% ／ アイユ 17.1% ／ アイブ 14.2% ／ リセンヌ 11.9% ／ エスパ 11.4%", font=f(16), fill="#dbe8f7")
    d.text((82, 458), "40代以上1位はイム・ヨンウン 28.4%（7年連続）／ 調査は7/4〜12/2、13歳以上5,259人の面接", font=f(15), fill="#a9c2dc")

    d.text((58, 526), "今日18:00 KBS Kpop『リムジンサービス』EP.248（ミナミ×キム・チェウォン「Bambi」）", font=f(18), fill="#ffffff")
    d.text((58, 566), "23日 CUホットパン3種 ／ 24日16:30 SBS歌謡大祭典30th DAY1 ／ 26日21:20 KBS芸能大賞", font=f(18), fill="#c5d8ee")
    d.text((58, 628), "※ 日時は各社発表にもとづきます。編成により変更の場合があります。", font=f(14), fill="#7d92ab")
    save_jpg(im, "rescene-dec22-news-hero")


def p1_gallup():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "韓国ギャラップ2026「今年を輝かせた歌手と歌」", "2026.7.4〜12.2・3回・全国13歳以上5,259人（30代以下2,103／40代以上3,156）面接調査")

    # left table
    d.text((44, 116), "30代以下 歌手TOP6", font=f(19), fill="#142132")
    cols = [(44, 70, "順位"), (118, 230, "歌手"), (352, 120, "支持率"), (474, 130, "メモ")]
    data = [
        [("1", 17), ("BTS", 17), ("22.6%", 17), ("4年ぶり1位", 13)],
        [("2", 17), ("アイユ", 17), ("17.1%", 17), ("", 13)],
        [("3", 17), ("アイブ", 17), ("14.2%", 17), ("", 13)],
        [("4", 17, "#b06a00"), ("リセンヌ", 17, "#b06a00"), ("11.9%", 17, "#b06a00"), ("初のTOP10", 13, "#b06a00")],
        [("5", 17), ("エスパ", 17), ("11.4%", 17), ("", 13)],
        [("6", 17), ("ブラックピンク", 16), ("10.7%", 17), ("", 13)],
    ]
    rows(d, 150, cols, data, rowh=44, hl=[3], hl_fill="#fff7e0")

    # right table
    d.text((640, 116), "30代以下 歌TOP5", font=f(19), fill="#142132")
    cols2 = [(640, 60, "順位"), (700, 240, "歌"), (944, 100, "支持率"), (1044, 120, "歌手")]
    data2 = [
        [("1", 16), ("突然", 16), ("6.5%", 16), ("I.O.I", 13)],
        [("2", 16), ("Good, Goodbye", 14), ("5.8%", 16), ("ファサ", 13)],
        [("3", 16), ("SWIM", 16), ("5.0%", 16), ("BTS", 13)],
        [("4", 16), ("BANG BANG", 14), ("4.8%", 16), ("アイブ", 13)],
        [("5", 16, "#b06a00"), ("LOVE ATTACK", 14, "#b06a00"), ("4.7%", 16, "#b06a00"), ("リセンヌ", 13, "#b06a00")],
    ]
    rows(d, 150, cols2, data2, rowh=44, hl=[4], hl_fill="#fff7e0")

    panel(d, [44, 456, 1156, 650], "#142132", border=None)
    d.text((68, 470), "40代以上：1位 イム・ヨンウン 28.4%（7年連続）／ 2位 チャン・ユンジョン 13.9% ／ 3位 イ・チャンウォン 11.3%", font=f(17), fill="#e6eefb")
    d.text((68, 504), "初の10位以内：30代以下はリセンヌ、アイルリット、アイオーアイ。40代以上はソン・シギョン。", font=f(16), fill="#c5d8ee")
    d.text((68, 538), "両年代で10位以内：アイユとBTSだけ ／ 「LOVE ATTACK」は2024年8月発売・2024年9月 メロン日間904位", font=f(16), fill="#c5d8ee")
    d.text((68, 576), "KTOPSTAR「最高のルーキー（女性）」3週連続1位 ／ YouTube韓国「2026年年末まとめ」4部門すべて", font=f(16), fill="#9db4cf")
    d.text((68, 614), "調査の標本誤差：30代以下 ±2.1ポイント ／ 40代以上 ±1.7ポイント（95%信頼水準）、回答率36.1%", font=f(14), fill="#7d92ab")
    save_jpg(im, "rescene-dec22-gallup-table")


# ============================================================ 2篇: デビュー初期ビハインド
def p2_hero():
    im = base_dark("#1a1310", "#3a2c24")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=GOLD)
    chip(d, 58, 30, "2024 → 2026 ・ デビュー初期ビハインド", size=17, pad=15,
         fill="#2c2118", fg="#f3dcb8", border="#6b5840")
    txt(d, (58, 74), "あの日の夜が、1位を作った。", 46, "#ffffff")
    txt(d, (58, 138), "水漏れの地下練習室 ／ 小学校の運動会 ／ メイの引き留め ／ 「寝なくていいから」", 19, "#f0e2cf")

    cards = [("2026.7 ・ MBC", "水漏れの地下練習室", "5人で水をかき出す\nエアコンなし\n「ずっと漕いでいた」", GOLD),
             ("2026.7 ・ MBC", "小学校の運動会", "スケジュールがない日\n行事の舞台へ\n「忙しくない時がない」", PINK),
             ("2026.8 ・ MBC", "メイを引き留めた日", "「一度だけ信じて」\nウォニが両親を説得\n「メイなしで1位なし」", LAV),
             ("2026.12 ・ YouTube", "「寝なくていいから」", "ミナミが夜の練習室へ\nウォニ涙\n「間違えたのは間違い」", BLUE)]
    card_row(d, cards, y1=188, y2=392, fill="#241c16", border="#5f4d3a", sub_color="#c9b69e")

    panel(d, [58, 410, 1156, 504], "#2a2018", border="#6b5840")
    d.text((82, 424), "ウォニ：「音楽番組も、私たちが出たいと言って出られるものではなかった」「ずっと漕いでいた」", font=f(16), fill="#f3e6d2")
    d.text((82, 458), "ミナミ：「私、寝なくていいから手伝うよ」と夜の練習室へ ／ ウォニ：「正直、間違えたのは間違いだ」", font=f(15), fill="#cdb99e")

    d.text((58, 526), "2024.3.26 デビュー（初週3万4,125枚） → 2026.11.3 『PULSE』初週60万枚・「With」2時間で1位", font=f(18), fill="#ffffff")
    d.text((58, 566), "2026.12.21 韓国ギャラップ「今年を輝かせた歌手」30代以下4位（11.9%）", font=f(18), fill="#e8d8c0")
    d.text((58, 628), "※ MBC『全知的おせっかい視点』（2026.7.4・11・8.8）と個人YouTube（12.6）の発言より", font=f(14), fill="#9a8870")
    save_jpg(im, "rescene-early-behind-hero")


def p2_timeline():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "デビュー初期から2026年へ｜数字の変化", "2024年3月26日のデビューから、2026年12月の韓国ギャラップ4位まで")
    cols = [(44, 170, "時期"), (220, 520, "出来事"), (750, 400, "数字・メモ")]
    data = [
        [("2024.03.26", 15), ("『Re:Scene』でデビュー", 16), ("初週 3万4,125枚", 15)],
        [("2024.08.27", 15), ("ミニ1集『SCENEDROME』「LOVE ATTACK」", 15), ("2作目", 14)],
        [("2024.09", 15), ("「LOVE ATTACK」メロン日間チャート初登場", 15), ("904位", 15)],
        [("2025年", 15), ("『Glow Up』『Dearest』『lip bomb』", 16), ("評価が先、知名度はこれから", 14)],
        [("2026.02.04", 15), ("ウォニ個人YouTube「アン・ウォン・ジャル・ブ」開設", 14), ("登録者249万人（12月）", 14)],
        [("2026.07.04・11", 15), ("MBC『全知的おせっかい視点』地下練習室・運動会・寮", 14), ("7/8 メロン1位", 14)],
        [("2026.07.14・25", 15), ("『The Show』初の音楽番組1位／『音楽中心』初の地上波1位", 14), ("『音楽中心』7/25", 14)],
        [("2026.11.03", 15), ("ミニ4集『PULSE』発売", 16), ("初週60万枚・「With」2時間で1位", 14)],
        [("2026.12.21", 15), ("韓国ギャラップ「今年を輝かせた歌手」", 16), ("30代以下4位 11.9%", 15)],
    ]
    rows(d, 112, cols, data, rowh=49, hl=[5, 7, 8], hl_fill="#eaf2fc")

    panel(d, [44, 588, 1156, 650], "#142132", border=None)
    d.text((68, 604), "初週3万4,125枚 → 初週60万枚。「急に見える数字」の間にも、ずっと漕いでいた時間がありました。", font=f(17), fill="#e6eefb")
    save_jpg(im, "rescene-early-behind-timeline")


# ============================================================ 3篇: 年末最終ガイド
def p3_hero():
    im = base_dark("#0e1a19", "#1f3b36")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=MINT)
    chip(d, 58, 30, "2026.12.22−31 ・ 年末最終ガイド", size=17, pad=15,
         fill="#16302c", fg="#bfeee1", border="#3f6b62")
    txt(d, (58, 74), "年末は、あと4つの放送。", 46, "#ffffff")
    txt(d, (58, 138), "24日SBS ／ 26日KBS ／ 29日MBC ／ 31日MBC ・ 聖水ポップアップ27日まで ・ ハリス12月31日まで", 19, "#d3efe8")

    cards = [("12/24 16:30", "SBS歌謡大祭典30th", "DAY1・スペシャル2種\n先輩後輩コラボ13チーム\n30周年名曲オマージュ5チーム", GOLD),
             ("12/26 21:20", "KBS芸能大賞", "ウォニ・ミナミが授賞者\n40周年祝賀ステージ\nKBS 2TV", MINT),
             ("12/29 20:50", "MBC放送芸能大賞", "ミナミMC（3人）\nウォニが授賞者\nベストカップル候補", BLUE),
             ("12/31 20:50", "MBC歌謡大祭典", "シャラウト\n37チーム出演\n30日はSBS芸能大賞", PINK)]
    card_row(d, cards, y1=188, y2=392, fill="#142c29", border="#356159", sub_color="#a8cdc6")

    panel(d, [58, 410, 1156, 504], "#16302d", border="#356159")
    d.text((82, 424), "聖水ポップアップ：12月27日20:00まで（10:00〜20:00・予約不要）／ ハリス×リセンヌ：12月31日まで", font=f(16), fill="#d9f0ea")
    d.text((82, 458), "年越し前の締切：MBCベストカップル投票 25日23:59 ／ 12月27日13:00 シーズングリーティング・ファンサイン会", font=f(15), fill="#a6ccc5")

    d.text((58, 526), "2027年1月9〜10日 第41回ゴールデンディスクアワード（ハノイVEC・初出演）", font=f(18), fill="#ffffff")
    d.text((58, 566), "1月16日 D AWARDS 2027 in PARIS 2日目（現地18:00）／ 2月19〜21日 初単独コンサート（オリンピックホール）", font=f(17), fill="#c5e5dd")
    d.text((58, 628), "※ 編成・特典は変更の可能性があります。当日の公式告知を確認してください。", font=f(14), fill="#7f9f99")
    save_jpg(im, "rescene-yearend-final-hero")


def p3_calendar():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "12月下から2027年2月｜リセンヌの予定表", "2026年12月22日時点で告知されている主な日程")
    cols = [(44, 130, "日付"), (180, 430, "予定"), (620, 300, "場所・媒体"), (930, 220, "メモ")]
    data = [
        [("12/22 18:00", 14), ("KBS Kpop『リムジンサービス』EP.248", 14), ("KBS Kpop YouTube", 14), ("ミナミ×キム・チェウォン", 13)],
        [("12/23", 14), ("CU ホットパン3種 発売", 14), ("CU", 14), ("しおり30種", 13)],
        [("12/24 16:30", 14), ("SBS『2026歌謡大祭典30th』DAY1", 14), ("一山KINTEX／SBS", 14), ("スペシャル2種", 13)],
        [("12/26 21:20", 14), ("KBS『2026芸能大賞』", 14), ("KBSホール／KBS 2TV", 14), ("授賞者・40周年舞台", 13)],
        [("12/27 13:00", 14), ("2027シーズングリーティング ファンサイン会", 13), ("当選者へ個別案内", 14), ("当選40人・非公開", 13)],
        [("12/29 20:50", 14), ("MBC『2026放送芸能大賞』", 14), ("MBC", 14), ("ミナミMC・ウォニ授賞者", 13)],
        [("12/30 20:30", 14), ("KBS2『ミュージックバンク in ジャパン』放送", 13), ("KBS 2TV・Wavve", 14), ("12/13 東京国立競技場", 13)],
        [("12/30 夜", 14), ("SBS『2026芸能大賞』", 14), ("SBS", 14), ("「Pretty Girl」コラボ予告", 13)],
        [("12/31 20:50", 14), ("MBC『2026歌謡大祭典：シャラウト』", 14), ("MBC", 14), ("37チーム出演", 13)],
        [("2027.1.9〜10", 14), ("第41回ゴールデンディスクアワード", 14), ("ハノイVEC（ベトナム）", 14), ("初出演", 13)],
        [("2027.1.16", 14), ("D AWARDS 2027 in PARIS 2日目", 14), ("プレニテュード・アリーナ", 14), ("現地18:00・チャンネルA", 13)],
        [("2027.2.19〜21", 14), ("初単独コンサート『NOTES : BLOOMING』", 13), ("オリンピックホール", 14), ("大田・光州・釜山も追加", 13)],
    ]
    rows(d, 112, cols, data, rowh=38, hl=[2, 5, 8, 9, 10, 11], hl_fill="#eaf7f3")

    panel(d, [44, 600, 1156, 650], "#142132", border=None)
    d.text((68, 612), "年越し前に終わる：聖水ポップアップ 27日20:00 ／ MBCベストカップル投票 25日23:59 ／ ハリス 31日", font=f(16), fill="#e6eefb")
    save_jpg(im, "rescene-yearend-final-calendar")


# ============================================================ 4篇: プロデューサー・キム・ヘス
def p4_hero():
    im = base_dark("#140f22", "#2e2450")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=LAV)
    chip(d, 58, 30, "PRODUCER ・ キム・ヘス（ザ・ミューズ取締役）", size=17, pad=15,
         fill="#20193a", fg="#d8ccfa", border="#5a4a8a")
    txt(d, (58, 74), "名曲は、こうして生まれた。", 46, "#ffffff")
    txt(d, (58, 138), "バークリー音楽大学 → The Muze → リセンヌ ／ 『YoYo』『Pinball』『Crash』", 19, "#e0d6fa")

    cards = [("YO YO ・ 2024", "練習生時代の約束", "「私たちはこういう音楽をする」\n会社を説得した曲\nデビュー作『Re:Scene』", LAV),
             ("Pinball ・ 2024", "社内で意見が分かれた", "それでも押した\nリセンヌらしさ\n『SCENEDROME』", BLUE),
             ("Crash ・ 2025", "飛行機で歌詞を執筆", "ゼナの感情表現が\n初めて表れた曲\n『Glow Up』", GOLD),
             ("5人の声", "全員がメイン", "リブ・ミナミがメインボーカル\n「全員がメインダンサーで\nメインボーカル」", MINT)]
    card_row(d, cards, y1=188, y2=392, fill="#1d1733", border="#4d4080", sub_color="#b6a8d9")

    panel(d, [58, 410, 1156, 504], "#241c40", border="#5a4a8a")
    d.text((82, 424), "キム・ヘス：「どんな香りをまとっても、自然に自分たちのものにしてしまう画用紙のようなグループ」", font=f(16), fill="#e6dcfb")
    d.text((82, 458), "担当曲：YoYo／Pinball／In my lotion／Mood／Crash／MVP／Love Echo ／ 代表イ・ジュホンと作曲チーム「The Muze」", font=f(15), fill="#b9aadb")

    d.text((58, 526), "2026.11.17 『Deja Vu』が60人オーケストラへ｜東亜放送芸術大学の学生が編曲・ブダペスト・スコアリング・オーケストラ演奏", font=f(17), fill="#ffffff")
    d.text((58, 566), "公開13日で再生49万6,000回・高評価1万7,000件・コメント1,800件以上 ／ 「NO AI. 100% HUMAN」", font=f(17), fill="#d4c8f0")
    d.text((58, 628), "※ IZM（2025.7.10）・コスモポリタン（2026.8.14）インタビューと各報道より", font=f(14), fill="#8d80ad")
    save_jpg(im, "rescene-producer-hero")


def p4_table():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "キム・ヘスが担当した曲｜プロデューサーの言葉で読む", "IZM（2025.7）・コスモポリタン（2026.8）インタビュー／収録作は公表された情報による")
    cols = [(44, 190, "曲（収録作）"), (250, 300, "プロデューサーが語ったポイント"), (570, 280, "メモ"), (870, 280, "手がかり")]
    data = [
        [("YoYo（Re:Scene）", 15, "#142132"), ("練習生時代からメンバーと聴いた曲", 14), ("会社を説得してデビュー作に", 14), ("チームのアイデンティティ", 13)],
        [("Pinball（SCENEDROME）", 15, "#142132"), ("社内で意見が分かれた", 14), ("それでも押した1曲", 14), ("キム・ヘスの色が濃い", 13)],
        [("In my lotion", 15, "#142132"), ("収録曲", 14), ("彼女の色が濃い", 14), ("—", 13)],
        [("Mood", 15, "#142132"), ("シングル収録曲", 14), ("彼女の色が濃い", 14), ("—", 13)],
        [("Crash（Glow Up）", 15, "#142132"), ("飛行機で歌詞を書いた", 14), ("ゼナの感情表現が初めて表れた", 14), ("メンバーとの相談を反映", 13)],
        [("MVP／Love Echo", 15, "#142132"), ("疲れた日に慰めたいと思って作った", 14), ("そばに長く残る曲", 14), ("ファンの人気曲", 13)],
    ]
    rows(d, 112, cols, data, rowh=48, hl=[0, 4], hl_fill="#f1ecff")

    panel(d, [44, 428, 1156, 650], "#1d1733", border=None)
    d.text((68, 442), "『Deja Vu』オーケストラ編曲版（2026.11.17公開）", font=f(22), fill="#ffffff")
    d.text((68, 480), "編曲：イ・ジンソル（東亜放送芸術大学作曲科に2024年入学） ／ 校内の楽譜公募で優秀作に", font=f(16), fill="#dcd2f3")
    d.text((68, 512), "演奏：ブダペスト・スコアリング・オーケストラ（ハンガリー）60人 ／ 制作陣の注記「NO AI. 100% HUMAN」", font=f(16), fill="#dcd2f3")
    d.text((68, 544), "公開13日で再生49万6,000回 ／ 高評価1万7,000件 ／ コメント1,800件以上", font=f(16), fill="#dcd2f3")
    d.text((68, 580), "反響：「なぜか涙が出る」「ジブリ作品のサウンドトラックのようだ」「この編曲で単独コンサートを開いてほしい」", font=f(15), fill="#b9aadb")
    d.text((68, 614), "ミナミがバブルで動画に触れたと知って見に来たファンのコメントも相次ぎました。", font=f(14), fill="#9c8fc2")
    save_jpg(im, "rescene-producer-songs-table")


# ============================================================ 5篇: サンチョンファン
def p5_hero():
    im = base_dark("#101828", "#263853")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=GOLD)
    chip(d, 58, 30, "2026 ・ DBR 455号 ／ サンチョンファン現象", size=17, pad=15,
         fill="#1c2a40", fg="#f0d9a8", border="#5f6f8a")
    txt(d, (58, 74), "コンビニのパンが、呼び戻した。", 46, "#ffffff")
    txt(d, (58, 138), "30〜40代男性ファン ／ CU「リセンヌパン」購買データ ／ DBRの分析", 19, "#dfe8f5")

    cards = [("30代以上の購入者", "70.3%", "一般キャラクターIPは44.8%\n40代が29.6%で最多\n50代以上も11.9%", GOLD),
             ("男性の購入者", "65.9%", "女性34.1%の約2倍\n10月初めの集計は69.1%\n30代男性が最多", BLUE),
             ("販売数", "470万個", "1か月で200万個\nコラボ弁当100万個\n売上約60億ウォン", PINK),
             ("DBRの結論", "生活の動線", "2世代のメロディ\n「おじさん」の代理人物\nコンビニ・銀行・野球場", MINT)]
    card_row(d, cards, y1=188, y2=392, fill="#18273c", border="#3f5270", sub_color="#a9bed6")

    panel(d, [58, 410, 1156, 504], "#1b2b42", border="#445a7a")
    d.text((82, 424), "「巨済ヤ〜ホ」（ミナミ）＋「ムソムノ」（ウォニ）＝2語・7音節。『LOVE ATTACK』は発売680日でメロンTOP100 1位", font=f(16), fill="#e1ebf7")
    d.text((82, 458), "DBR 455号（2026年12月2日号）・音楽評論家イム・ヒユン「K-POPから離れていた3040男性を呼び戻したリセンヌ」", font=f(15), fill="#a9c1db")

    d.text((58, 526), "CUの購入データ（2026.9.17〜10.28）：30代以上70.3% ／ 40代29.6% ／ 30代28.8% ／ 20代23.2%", font=f(18), fill="#ffffff")
    d.text((58, 566), "販売数：10月初め60万個 → 3週間で100万個 → 10/28までに150万個 → 1か月で200万個 → 12月初め470万個", font=f(17), fill="#c9dbee")
    d.text((58, 628), "※ 購入者データはCUの発表・各報道によります。販売数は時期ごとの集計です。", font=f(14), fill="#8098b3")
    save_jpg(im, "rescene-uncle-fans-hero")


def p5_data():
    im = base_light()
    d = ImageDraw.Draw(im)
    head(d, "「リセンヌパン」は誰が買ったか｜CU購買データと3つの入口", "CU・2026.9.17〜10.28の購入データ／一般的なキャラクターIP商品はCUの2026年1〜9月データ")

    d.text((44, 116), "購入者の層", font=f(19), fill="#142132")
    cols = [(44, 240, "層"), (290, 180, "リセンヌパン"), (480, 260, "キャラクターIP商品")]
    data = [
        [("30代以上", 16), ("70.3%", 17, "#b06a00"), ("44.8%", 16)],
        [("40代", 16), ("29.6%", 17, "#b06a00"), ("—", 15)],
        [("30代", 16), ("28.8%", 17), ("28.0%", 16)],
        [("20代", 16), ("23.2%", 17), ("33.6%", 16)],
        [("50代以上", 16), ("11.9%", 17, "#b06a00"), ("3.6%", 16)],
    ]
    rows(d, 150, cols, data, rowh=46, hl=[0, 4], hl_fill="#fff7e0")

    # right: 3 entrances
    panel(d, [760, 112, 1156, 404], "#eef4fb", border="#c9d9ea")
    d.text((780, 124), "戻ってきた3つの入口", font=f(19), fill="#142132")
    ys = [164, 240, 316]
    items = [("1. 音楽", "2世代アイドルを思わせるメロディ\nKARA「Pretty Girl」リメイクも"),
             ("2. おじさんという代理人物", "ウォニの個人チャンネル、ケイカーの\n「私の研修おじさん」"),
             ("3. 生活消費の動線", "コンビニ・銀行・野球場・カフェ・スマホ")]
    for (t, s), y in zip(items, ys):
        d.text((780, y), t, font=f(16), fill="#142132")
        for i, ln in enumerate(s.split("\n")):
            d.text((780, y + 24 + i * 20), ln, font=f(13), fill="#4f6279")

    # bottom sales trajectory
    panel(d, [44, 432, 1156, 650], "#142132", border=None)
    d.text((68, 446), "販売数の推移（リセンヌパン5種・CU）", font=f(20), fill="#ffffff")
    steps = [("9/17", "発売"), ("10/1", "60万個"), ("3週間", "100万個"), ("10/28", "150万個"), ("1か月", "200万個"), ("12月", "470万個")]
    x = 80
    for i, (top, val) in enumerate(steps):
        d.text((x, 488), top, font=f(15), fill="#9db4cf")
        d.text((x, 512), val, font=f(22), fill="#ffffff")
        if i < len(steps) - 1:
            d.text((x + 148, 508), "→", font=f(20), fill="#66c0f4")
        x += 176
    d.text((68, 566), "コラボ弁当2種：発売1か月弱で100万個・売上約60億ウォン ／ フォトカードは27種→28種 ／ 男性65.9%・女性34.1%", font=f(15), fill="#d6e2f0")
    d.text((68, 600), "DBRの分析：「離れた顧客がなぜ市場を離れたのかを調べ、再び消費に参加するきっかけと環境を用意する」", font=f(15), fill="#a9c1db")
    save_jpg(im, "rescene-uncle-fans-data")


if __name__ == "__main__":
    p1_hero()
    p1_gallup()
    p2_hero()
    p2_timeline()
    p3_hero()
    p3_calendar()
    p4_hero()
    p4_table()
    p5_hero()
    p5_data()
