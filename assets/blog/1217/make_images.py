#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 リセンヌ専用 日本語5篇 images, 1200x675 JPG (2 per post)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imgkit import (W, H, f, tw, wrap, grad, txt, chip, panel)
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))

PINK = "#f2a8c8"
PINK_D = "#b8508a"
LAV = "#b9a6f0"
MINT = "#7fd8bd"
GOLD = "#f2cf8a"
SKY = "#8fc4f2"
INK = "#101828"


def save_jpg(im, name):
    p = os.path.join(OUT, name + ".jpg")
    im.convert("RGB").save(p, "JPEG", quality=86, optimize=True, progressive=True)
    print("saved", name, im.size, os.path.getsize(p) // 1024, "KB")


def base_dark(c1="#120a1c", c2="#2c1839"):
    return grad((W, H), c1, c2)


def base_light(c1="#fbf9fc", c2="#ebe4f3"):
    return grad((W, H), c1, c2)


def head(d, title, sub=None, h=100, fill="#241433"):
    d.rectangle([0, 0, W, h], fill=fill)
    d.text((44, 18), title, font=f(30), fill="#ffffff")
    if sub:
        d.text((44, h - 28), sub, font=f(15), fill="#c8a9d8")


def rows(d, y0, cols, data, rowh=52, hl=None, last_right=44, head_fill=None):
    for x, w, h in cols:
        d.text((x, y0), h, font=f(15), fill="#6b5578")
    d.line([(cols[0][0], y0 + 25), (W - last_right, y0 + 25)], fill="#d6c4e2", width=2)
    y = y0 + 35
    for i, row in enumerate(data):
        if hl is not None and i == hl:
            d.rectangle([cols[0][0] - 12, y, W - last_right + 8, y + rowh - 4],
                        fill=head_fill or "#f9e8f2")
        for (x, w, _), cell in zip(cols, row):
            d.text((x, y + 9), cell[0], font=f(cell[1] if len(cell) > 1 else 18),
                   fill=cell[2] if len(cell) > 2 else "#2a1f33")
        d.line([(cols[0][0], y + rowh - 6), (W - last_right, y + rowh - 6)], fill="#e6d9ee", width=1)
        y += rowh
    return y


# ============================================================ 1篇: 2026年芸能10大ニュース
def p1_hero():
    im = base_dark("#150c1e", "#341440")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=PINK)
    chip(d, 58, 34, "ニューシス選定 2026年芸能10大ニュース⑥", size=17, pad=15,
         fill="#241733", fg="#f3c2dc", border="#6b4a80")
    txt(d, (58, 80), "904位から、1位へ。", 54, "#ffffff")
    txt(d, (58, 150), "「巨済ヤホー」が2年でひっくり返したもの", 30, "#f6d7e8")

    steps = [("2024.09", "Melon日間", "904位", "#7d6a92"),
             ("2026.07.08", "TOP100", "1位", PINK),
             ("2026.11.03", "『PULSE』発表", "2時間で1位", PINK),
             ("2026.12.17", "10大ニュース⑥", "選定", GOLD)]
    x = 58
    for date, mid, value, color in steps:
        panel(d, [x, 214, x + 254, 386], "#1e1429", border="#5f446f")
        d.text((x + 20, 232), date, font=f(17), fill="#b79ac8")
        d.text((x + 20, 266), mid, font=f(18), fill="#d9c9e6")
        d.text((x + 20, 306), value, font=f(34), fill=color)
        x += 272

    panel(d, [58, 410, 1156, 520], "#1c1327", border="#6b4a80")
    d.text((82, 428), "10大ニュースが拾ったのは、点数ではなく順番でした。", font=f(20), fill=PINK)
    d.text((82, 466), "904位で始まった「LOVE ATTACK」→ 338日後にTOP100 → 「Pretty Girl」で1位。", font=f(19), fill="#f0e6f7")
    d.text((82, 498), "ことば（巨済ヤホー）が先に広がり、数字が後からついてきた2年です。", font=f(19), fill="#c9b6d8")

    d.text((58, 552), "12月17日は、その現在地が見える日です。", font=f(24), fill="#ffffff")
    d.text((58, 596), "10:00 聖水ポップアップ開幕 ／ 19:00 UPコノ2 EP.9 ／ 12.18 カウモール初回", font=f(18), fill="#bfa9cf")
    d.text((58, 634), "※ 日時は各社発表にもとづきます。変更される場合があります。", font=f(14), fill="#8f7ba0")
    save_jpg(im, "rescene-yahoo-top10-hero")


def p1_calendar():
    im = base_light("#fdfafe", "#ece5f4")
    d = ImageDraw.Draw(im)
    head(d, "12月17日〜31日、リセンヌの予定", "2026年12月17日時点で告知されているもの")
    cols = [(44, 120, "日付"), (176, 470, "何があるか"), (660, 210, "チャンネル"), (890, 240, "時間・条件")]
    data = [
        [("12/17 木", 17), ("香水ポップアップ開幕（〜12/27）", 17), ("聖水プレイエックス", 16), ("10:00〜20:00", 16)],
        [("12/17 木", 17), ("「UPコノ2」シーズン2 EP.9", 17), ("SBS KPOP YouTube", 16), ("19:00", 16)],
        [("12/18 金", 17), ("「カウモール」初回", 17), ("ENA・Disney+", 16), ("20:30", 16)],
        [("12/19 土", 17), ("『PULSE』ファンサイン会", 17), ("マイスターグッズ", 16), ("14:00", 16)],
        [("12/20 日", 17), ("デビュー1000日・新沙駅広告開始", 17), ("新沙駅 B13", 16), ("〜1/2", 16)],
        [("12/24 木", 17), ("SBS歌謡大戦", 17), ("SBS", 16), ("出演", 16)],
        [("12/29 火", 17), ("MBC放送芸能大賞（ミナミMC）", 17), ("MBC", 16), ("20:50", 16)],
        [("12/30 水", 17), ("ミュージックバンク in JAPAN 放送", 17), ("KBS 2TV", 16), ("20:30", 16)],
        [("12/31 木", 17), ("MBC歌謡大祭典 SHOUT OUT", 17), ("MBC", 16), ("20:50", 16)],
    ]
    rows(d, 108, cols, data, rowh=45, hl=0)
    panel(d, [44, 570, 1156, 636], "#ffffff", border="#e0d0ea")
    d.text((68, 588), "今日（12/17）は、10時のポップアップと19時のEP.9が同じ日に重なります。", font=f(18), fill="#3b2f45")
    save_jpg(im, "rescene-yahoo-top10-calendar")


# ============================================================ 2篇: 2024年デビュー初期
def p2_hero():
    im = base_dark("#0f1420", "#1f3049")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=SKY)
    chip(d, 58, 34, "2024 DEBUT YEAR ／ FIRST WEEK", size=17, pad=15,
         fill="#182234", fg="#bcd8f6", border="#3f5a7d")
    txt(d, (58, 80), "2024年、はじまりの1年。", 52, "#ffffff")
    txt(d, (58, 148), "初週3万4,125枚から始まった5か月", 30, "#cfe0f5")

    boxes = [("2024.03.26", "『Re:Scene』", "初週 34,125枚", "デビュー"),
             ("2024.08.27", "『SCENEDROME』", "初週 33,734枚", "5か月後"),
             ("2026.11.03", "『PULSE』", "初週 602,688枚", "2年7か月後")]
    x = 58
    for date, alb, val, note in boxes:
        panel(d, [x, 214, x + 340, 400], "#16202f", border="#33465f")
        d.text((x + 22, 232), date, font=f(17), fill="#93a8c2")
        d.text((x + 22, 264), alb, font=f(24), fill="#ffffff")
        d.text((x + 22, 314), val, font=f(30), fill=SKY)
        d.text((x + 22, 362), note, font=f(16), fill="#93a8c2")
        x += 358

    panel(d, [58, 426, 1156, 520], "#16202f", border="#33465f")
    d.text((82, 444), "デビュー初週の34,125枚は、当時のガールズグループ・デビュー作の初週で歴代10位。", font=f(19), fill="#dbe8f7")
    d.text((82, 478), "その5か月後の2作目は、33,734枚で前作をわずかに下回りました。", font=f(19), fill="#a9c0d8")

    d.text((58, 550), "数字が増え始めたのは、デビューから1年4か月後の『Dearest』からです。", font=f(21), fill="#ffffff")
    d.text((58, 592), "この記事は、その手前の2024年に何があったかを並べ直します。", font=f(19), fill="#9fb6cf")
    d.text((58, 634), "※ 初週売上はHANTEO CHART集計。出典：Wikipedia・各社発表。", font=f(14), fill="#7f93ab")
    save_jpg(im, "rescene-2024-debut-hero")


def p2_chart():
    im = base_light("#f8fafd", "#e6ecf4")
    d = ImageDraw.Draw(im)
    head(d, "初週売上の6作", "2024年3月〜2026年11月（HANTEO CHART）", fill="#16273c")

    bars = [("Re:Scene", 34125, "34,125枚", "2024.03", "#8fb4d8"),
            ("SCENEDROME", 33734, "33,734枚", "2024.08", "#8fb4d8"),
            ("Glow Up", 41314, "41,314枚", "2025.02", "#a9c6e2"),
            ("Dearest", 88245, "88,245枚", "2025.07", "#7fa8d2"),
            ("lip bomb", 104406, "10万4,406枚", "2025.11", "#6f9bcb"),
            ("PULSE", 602688, "60万2,688枚", "2026.11", "#3d6a9c")]
    y = 128
    for name, v, label, date, color in bars:
        d.text((44, y + 2), name, font=f(19), fill="#16273c")
        d.text((44, y + 26), date, font=f(14), fill="#6b7d92")
        w = int(560 * (v / 602688) ** 0.5)
        d.rounded_rectangle([250, y + 8, 250 + max(6, w), y + 34], radius=7, fill=color)
        d.text((250 + max(6, w) + 14, y + 8), label, font=f(18), fill="#2b4a6e")
        y += 66

    panel(d, [44, 540, 1156, 636], "#ffffff", border="#d4e0ee")
    d.text((68, 556), "2024年の2作は横ばい、2025年から上向き、2026年に3桁の伸び。", font=f(19), fill="#24384f")
    d.text((68, 592), "バーは平方根で縮尺しているため、長さの比は枚数の比ではありません。", font=f(15), fill="#6b7d92")
    save_jpg(im, "rescene-2024-firstweek-chart")


# ============================================================ 3篇: 香水ポップアップ開幕
def p3_hero():
    im = base_dark("#1b0f16", "#3d1a2a")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=PINK)
    chip(d, 58, 34, "THE OTHER STAGE × RESCENE ／ ACT I", size=17, pad=15,
         fill="#2a1620", fg="#f0c3d6", border="#7d4a5c")
    txt(d, (58, 80), "12月17日10時、開幕。", 52, "#ffffff")
    txt(d, (58, 148), "公式価格が出そろった4つの香り", 30, "#f3d7e2")

    prices = [("10 mL", "5万ウォン", "定価 5万5,000"),
              ("50 mL", "13万8,000", "定価 16万8,000"),
              ("4種セット", "20万ウォン", "定価 22万8,000"),
              ("ハンドクリーム", "2万4,000", "定価 3万5,000")]
    x = 58
    for label, val, orig in prices:
        panel(d, [x, 212, x + 262, 372], "#2a1620", border="#7d4a5c")
        d.text((x + 20, 230), label, font=f(18), fill="#c79bb0")
        d.text((x + 20, 268), val, font=f(30), fill="#ffffff")
        d.text((x + 20, 322), orig, font=f(15), fill="#b58c9e")
        x += 276

    panel(d, [58, 396, 1156, 512], "#2a1620", border="#7d4a5c")
    d.text((82, 414), "会場：聖水プレイエックス・スタジオ（ソウル城東区ヨンムジャンギル73）", font=f(19), fill="#f7e8ef")
    d.text((82, 450), "会期：2026.12.17（木）〜12.27（日） 10:00〜20:00 ／ 予約不要", font=f(19), fill="#f7e8ef")
    d.text((82, 484), "オンラインは会期後の販売。いま公式サイトは「品切れ」表示です。", font=f(18), fill=PINK)

    d.text((58, 544), "迷うのは、どの香りを選ぶかだけ。", font=f(24), fill="#ffffff")
    d.text((58, 588), "Scene 01 ベリー ／ 02 シトラス ／ 03 ティー ／ 04 バニラ", font=f(19), fill="#e8cfdb")
    d.text((58, 628), "※ 価格は2026年12月17日、ブランド公式ストア表示による。", font=f(14), fill="#a97f92")
    save_jpg(im, "rescene-popup-open-hero")


def p3_scent_map():
    im = base_light("#fdfafb", "#f2e7ec")
    d = ImageDraw.Draw(im)
    head(d, "4つの香り、4つの場面", "ノート構成と元になった曲（公式ストア表記）", fill="#3a1c28")

    cards = [("SCENE 01", "SOMETHING BERRY SPECIAL", "GREEN ACCORD・BLACK CURRANT・JASMINE", "『MVP』／メイ", "#f7dbe7"),
             ("SCENE 02", "NICE TO MEET ME", "MANDARIN・LILY OF VALLEY・MUSK", "『INSIDE OUT』／ゼナ", "#f3e6f7"),
             ("SCENE 03", "AFTERNOON TEASE", "BERGAMOT・ROSE・BLACK TEA", "『NEW WORLD』／ー", "#e6eef7"),
             ("SCENE 04", "BED IDEA", "JUNIPERBERRY・MUGUET・VANILLA", "『COTTON CANDY』／ミナミ", "#efe8db")]
    pos = [(44, 116), (612, 116), (44, 344), (612, 344)]
    for (scene, name, notes, song, color), (x, y) in zip(cards, pos):
        panel(d, [x, y, x + 544, y + 208], "#ffffff", border="#e6d2db")
        d.rectangle([x, y, x + 544, y + 8], fill=color)
        d.text((x + 22, y + 24), scene, font=f(15), fill="#a8446c")
        d.text((x + 22, y + 52), name, font=f(21), fill="#3a1c28")
        d.text((x + 22, y + 92), notes, font=f(16), fill="#5f4a54")
        d.text((x + 22, y + 126), "元になった曲：", font=f(15), fill="#8a737d")
        d.text((x + 150, y + 124), song, font=f(17), fill="#8d3055")
        d.text((x + 22, y + 166), "10mL 5万ウォン ／ 50mL 13万8,000ウォン", font=f(15), fill="#6b5560")

    d.text((44, 578), "メンバーが選んだのは、メイ＝01、ゼナ＝02、ミナミ＝04。03はライブで名前だけ先に公開されました。", font=f(16), fill="#7a5563")
    d.text((44, 610), "※ 香りの感じ方は人によって違います。会場の試香紙で確かめてください。", font=f(15), fill="#8a737d")
    save_jpg(im, "rescene-popup-scent-map")


# ============================================================ 4篇: 5人の組み合わせ
def p4_hero():
    im = base_dark("#141018", "#2f2234")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=LAV)
    chip(d, 58, 34, "5 MEMBERS ／ 10 PAIRS", size=17, pad=15,
         fill="#231a28", fg="#d6c8f4", border="#5f4a70")
    txt(d, (58, 80), "5人なら、組み合わせは10通り。", 48, "#ffffff")
    txt(d, (58, 146), "ペアで見ると、リセンヌの仕事が分かる", 29, "#ded4f6")

    names = ["ウォニ", "リブ", "ミナミ", "メイ", "ゼナ"]
    x = 58
    for n in names:
        w = tw(d, n, f(24)) + 44
        d.rounded_rectangle([x, 202, x + w, 254], radius=26, fill="#2a2130", outline="#6d4a5f", width=2)
        d.text((x + 22, 214), n, font=f(24), fill="#ffffff")
        x += w + 14

    pairs = [("ウォニ × ミナミ", "巨済 → 東京のデュエット", "「晩餐歌」「巨済ヤホー」"),
             ("メイ × ゼナ", "最年少コンビのMC", "「UPコノ2」3年目"),
             ("リブ × メイ", "キャラクターとステージ", "「リトとメト」"),
             ("ウォニ × リブ", "ライブの2人", "12/16 ポップアップ前夜"),
             ("ミナミ × ゼナ", "広告の2人", "ハンスキン・ホリデー")]
    y = 288
    for pair, what, note in pairs:
        panel(d, [58, y, 1156, y + 62], "#1f1926", border="#4f3d5c")
        d.text((82, y + 8), pair, font=f(21), fill=PINK)
        d.text((360, y + 10), what, font=f(19), fill="#efe4f7")
        d.text((790, y + 12), note, font=f(16), fill="#b7a3c4")
        y += 70

    d.text((58, 646), "残りの5組は、ステージ・雑誌・配信で少しずつ出てきます。", font=f(17), fill="#a894b6")
    save_jpg(im, "rescene-member-pairs-hero")


def p4_table():
    im = base_light("#fbf9fe", "#eae4f5")
    d = ImageDraw.Draw(im)
    head(d, "よく見る組み合わせと、その現場", "2026年11〜12月に確認できたもの", fill="#2a2340")
    cols = [(44, 200, "ペア"), (256, 330, "一緒にやっていること"), (600, 300, "見られる場所"), (910, 230, "時期")]
    data = [
        [("ウォニ×ミナミ", 18), ("デュエット「晩餐歌」", 17), ("東京公演・KBS放送", 16), ("12/13・12/30", 16)],
        [("メイ×ゼナ", 18), ("MC「UPコノ2」", 17), ("SBS KPOP YouTube", 16), ("毎週木19:00", 16)],
        [("リブ×メイ", 18), ("CUキャラクター「リトとメト」", 17), ("全国CU店舗", 16), ("11/20〜", 16)],
        [("ウォニ×リブ", 18), ("YouTubeライブ", 17), ("公式チャンネル", 16), ("12/16", 16)],
        [("ミナミ×ゼナ", 18), ("ハンスキン モデル", 17), ("ブランドSNS・店頭", 16), ("11/18〜12/31", 16)],
        [("ウォニ×ゼナ", 18), ("「AAA 2026」2日目", 17), ("Disney+配信", 16), ("12/6", 16)],
    ]
    rows(d, 110, cols, data, rowh=58, hl=0)

    panel(d, [44, 470, 1156, 560], "#ffffff", border="#ded2ee")
    d.text((68, 486), "ペアの多くは「曲」ではなく「仕事」で組まれています。", font=f(19), fill="#2a2340")
    d.text((68, 520), "MC、広告、キャラクター、ライブ。5人を2人ずつに分けると、グループの収入源が見えます。", font=f(18), fill="#61537a")

    panel(d, [44, 578, 1156, 632], "#f8f2ff", border="#ded2ee")
    d.text((68, 592), "以外の5組（リブ×ゼナ、ウォニ×メイ、リブ×ミナミ、メイ×ミナミ、ウォニ×ゼナ）は単独では少ない組み合わせです。", font=f(15), fill="#7a68a0")
    save_jpg(im, "rescene-member-pairs-table")


# ============================================================ 5篇: デビュー1000日
def p5_hero():
    im = base_dark("#131018", "#2b2438")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 12, H], fill=GOLD)
    chip(d, 58, 34, "DEBUT 2024.03.26 → 2026.12.20", size=17, pad=15,
         fill="#211b26", fg="#f0dcb0", border="#6b5a3f")
    txt(d, (58, 76), "D＋1000", 84, "#ffffff")
    txt(d, (58, 176), "1000日目は、新沙駅の広告から始まる", 28, "#f4e4c4")

    ms = [("D＋1", "2024.03.26", "『Re:Scene』デビュー"),
          ("D＋100", "2024.07.03", "100日"),
          ("D＋500", "2025.08.07", "500日"),
          ("D＋1000", "2026.12.20", "新沙駅 B13 点灯")]
    x = 58
    for dday, date, note in ms:
        panel(d, [x, 232, x + 262, 386], "#1e1a24", border="#554a3c")
        d.text((x + 20, 250), dday, font=f(26), fill=GOLD)
        d.text((x + 20, 292), date, font=f(17), fill="#c9bfae")
        d.text((x + 20, 330), note, font=f(15), fill="#a99e8e")
        x += 276

    panel(d, [58, 412, 1156, 520], "#1c1822", border="#5f5240")
    d.text((82, 430), "1000日のあいだに、初週売上は34,125枚から602,688枚へ。", font=f(20), fill="#f4e4c4")
    d.text((82, 466), "Melon 904位で始まった曲は、1位になりました。", font=f(20), fill="#e8dcc6")
    d.text((82, 498), "数字の出どころが、事務所からファンへ移った1000日です。", font=f(18), fill="#b8ab95")

    d.text((58, 552), "12月20日〜1月2日：新沙駅2番出口 B13 電光板", font=f(19), fill="#ffffff")
    d.text((58, 590), "12月20日〜1月19日：新沙駅6番出口前 タクシーシェルター", font=f(19), fill="#d6c9b2")
    d.text((58, 632), "※ ファンダムによる広告。設置・表示は運営側の事情で変わる場合があります。", font=f(14), fill="#8f8574")
    save_jpg(im, "rescene-1000days-hero")


def p5_numbers():
    im = base_light("#fdfbf8", "#efe9e0")
    d = ImageDraw.Draw(im)
    head(d, "1000日を、4つの数字で", "いずれも2026年12月17日までに公表された値", fill="#322a1e")

    items = [("34,125 → 602,688", "初週売上（枚）", "『Re:Scene』2024 → 『PULSE』2026"),
             ("904 → 1", "Melon日間 → TOP100", "「LOVE ATTACK」から「Pretty Girl」まで"),
             ("5分", "単独コンサート一般販売", "ソウル3公演 全席完売"),
             ("731万4,194", "12月アイドルグループ評判", "肯定率93.48%・統合カテゴリー1位")]
    pos = [(44, 116), (612, 116), (44, 336), (612, 336)]
    for (big, label, note), (x, y) in zip(items, pos):
        panel(d, [x, y, x + 544, y + 196], "#ffffff", border="#e0d6c6")
        d.text((x + 24, y + 24), label, font=f(17), fill="#8a7a5e")
        d.text((x + 24, y + 60), big, font=f(40), fill="#322a1e")
        d.text((x + 24, y + 128), note, font=f(15), fill="#6b5f4a")

    panel(d, [44, 556, 1156, 636], "#fdf6e8", border="#e0d6c6")
    d.text((68, 572), "100日・500日・1000日と、区切りを作ってきたのは事務所ではなくファンダムでした。", font=f(18), fill="#5f5230")
    d.text((68, 604), "誕生日広告の達成率267.92%と259.82%も、同じやり方の延長にあります。", font=f(16), fill="#7a6a45")
    save_jpg(im, "rescene-1000days-numbers")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    funcs = {
        "1": [p1_hero, p1_calendar],
        "2": [p2_hero, p2_chart],
        "3": [p3_hero, p3_scent_map],
        "4": [p4_hero, p4_table],
        "5": [p5_hero, p5_numbers],
    }
    for key, fs in funcs.items():
        if which in ("all", key):
            for fn in fs:
                fn()
