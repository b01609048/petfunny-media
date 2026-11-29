import sys, os, math
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
S = 2
W, H = 1080 * S, 1350 * S
def s(v): return int(v * S)

def font(weight, size):
    path = f"/usr/share/fonts/opentype/noto/NotoSansCJK-{weight}.ttc"
    for i in range(10):
        try:
            f = ImageFont.truetype(path, s(size), index=i)
        except Exception:
            break
        if "TC" in f.getname()[0]:
            return f
    return ImageFont.truetype(path, s(size))

CREAM = (255, 246, 232)
ORANGE = (255, 159, 67)
DARK = (74, 52, 40)
SOFT = (255, 226, 190)
WHITE = (255, 255, 255)

def E(d, cx, cy, rx, ry, fill):
    d.ellipse([s(cx-rx), s(cy-ry), s(cx+rx), s(cy+ry)], fill=fill)

def dog(d, cx, cy, k):
    E(d, cx-k*62, cy+k*5, k*28, k*48, (138, 90, 59))
    E(d, cx+k*62, cy+k*5, k*28, k*48, (138, 90, 59))
    E(d, cx, cy, k*70, k*64, (233, 185, 138))
    E(d, cx, cy+k*25, k*40, k*30, (255, 244, 230))
    E(d, cx-k*27, cy-k*8, k*8, k*10, (43, 30, 22)); E(d, cx+k*27, cy-k*8, k*8, k*10, (43, 30, 22))
    E(d, cx-k*24, cy-k*12, k*3, k*3, WHITE); E(d, cx+k*30, cy-k*12, k*3, k*3, WHITE)
    E(d, cx, cy+k*12, k*12, k*8, (43, 30, 22))
    E(d, cx, cy+k*36, k*7, k*9, (255, 126, 138))

def cat(d, cx, cy, k):
    col = (245, 166, 80)
    d.polygon([(s(cx-k*62), s(cy-k*10)), (s(cx-k*50), s(cy-k*80)), (s(cx-k*10), s(cy-k*50))], fill=col)
    d.polygon([(s(cx+k*62), s(cy-k*10)), (s(cx+k*50), s(cy-k*80)), (s(cx+k*10), s(cy-k*50))], fill=col)
    d.polygon([(s(cx-k*52), s(cy-k*22)), (s(cx-k*46), s(cy-k*62)), (s(cx-k*22), s(cy-k*44))], fill=(255, 190, 180))
    d.polygon([(s(cx+k*52), s(cy-k*22)), (s(cx+k*46), s(cy-k*62)), (s(cx+k*22), s(cy-k*44))], fill=(255, 190, 180))
    E(d, cx, cy, k*72, k*60, col)
    for dx in (-14, 0, 14):
        d.line([(s(cx+k*dx), s(cy-k*58)), (s(cx+k*dx*0.8), s(cy-k*38))], fill=(205, 120, 50), width=s(k*5))
    E(d, cx, cy+k*24, k*34, k*22, (255, 244, 230))
    E(d, cx-k*26, cy-k*6, k*9, k*11, (43, 30, 22)); E(d, cx+k*26, cy-k*6, k*9, k*11, (43, 30, 22))
    E(d, cx-k*23, cy-k*10, k*3, k*3, WHITE); E(d, cx+k*29, cy-k*10, k*3, k*3, WHITE)
    d.polygon([(s(cx-k*7), s(cy+k*10)), (s(cx+k*7), s(cy+k*10)), (s(cx), s(cy+k*18))], fill=(240, 120, 130))
    for side in (-1, 1):
        for i in range(3):
            d.line([(s(cx+side*k*30), s(cy+k*(20+i*7))), (s(cx+side*k*85), s(cy+k*(12+i*12)))], fill=DARK, width=s(k*1.6))

def base(title, sub, mascot):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([s(0), s(0), s(1080), s(300)], radius=0, fill=ORANGE)
    # paw dots
    for x, y in [(70, 60), (1010, 250), (980, 70)]:
        E(d, x, y, 14, 12, (255, 190, 120))
    tf = font("Black", 76)
    d.text((s(70), s(78)), title, font=tf, fill=WHITE)
    d.text((s(72), s(190)), sub, font=font("Medium", 36), fill=(255, 240, 220))
    if mascot == "cat": cat(d, 920, 175, 1.25)
    elif mascot == "dog": dog(d, 920, 170, 1.3)
    else:
        cat(d, 860, 185, 0.95); dog(d, 980, 170, 0.95)
    d.text((s(70), s(1270)), "@petfunny.tw ｜ 毛孩日常 Paw Daily", font=font("Medium", 30), fill=(170, 130, 100))
    return img, d

def rows_card(name, title, sub, mascot, rows, left_w=300):
    img, d = base(title, sub, mascot)
    y = 360
    rh = 168
    for i, (a, b) in enumerate(rows):
        d.rounded_rectangle([s(60), s(y), s(1020), s(y+rh-24)], radius=s(28), fill=WHITE)
        d.rounded_rectangle([s(60), s(y), s(60+left_w), s(y+rh-24)], radius=s(28), fill=SOFT)
        d.rectangle([s(60+left_w-30), s(y), s(60+left_w), s(y+rh-24)], fill=SOFT)
        fa = font("Black", 40)
        bw = d.textlength(a, font=fa)
        d.text((s(60) + (s(left_w) - bw) / 2, s(y + 44)), a, font=fa, fill=DARK)
        d.text((s(60 + left_w + 36), s(y + 44)), b, font=font("Bold", 40), fill=DARK)
        y += rh
    img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, name), quality=92)


# ---------- week 7 ----------
def ctext(d, cx, y, txt, f, col):
    tw = d.textlength(txt, font=f)
    d.text((s(cx) - tw / 2, s(y)), txt, font=f, fill=col)

def vtext(d, x, cy, txt, f, col, center=None):
    bb = d.textbbox((0, 0), txt, font=f)
    if center is not None:
        x = center - (bb[2]-bb[0]) / S / 2 - bb[0] / S
    d.text((s(x), s(cy) - (bb[3]-bb[1]) / 2 - bb[1]), txt, font=f, fill=col)

def label_rows(d, rows, y, rh, left_w, lsize=36, rsize=38):
    for a, b in rows:
        d.rounded_rectangle([s(60), s(y), s(1020), s(y+rh-18)], radius=s(26), fill=WHITE)
        d.rounded_rectangle([s(60), s(y), s(60+left_w), s(y+rh-18)], radius=s(26), fill=SOFT)
        d.rectangle([s(60+left_w-30), s(y), s(60+left_w), s(y+rh-18)], fill=SOFT)
        cy = y + (rh-18)/2
        vtext(d, 0, cy, a, font("Black", lsize), DARK, center=60+left_w/2)
        vtext(d, 60+left_w+32, cy, b, font("Bold", rsize), DARK)
        y += rh

def paw(d, cx, cy, k, col):
    E(d, cx, cy+18*k, 30*k, 24*k, col)
    for dx, dy in [(-30, -14), (-11, -32), (11, -32), (30, -14)]:
        E(d, cx+dx*k, cy+dy*k, 10*k, 12*k, col)


RED = (220, 80, 70)
MUTED = (170, 130, 100)
STAR_ON = (255, 180, 40)
STAR_OFF = (230, 215, 195)

def star(d, cx, cy, r, col):
    pts = []
    for i in range(10):
        ang = -math.pi/2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((s(cx + rr*math.cos(ang)), s(cy + rr*math.sin(ang))))
    d.polygon(pts, fill=col)

def stars(d, x, cy, n, r=16, gap=36):
    for i in range(5):
        star(d, x + i*gap, cy, r, STAR_ON if i < n else STAR_OFF)

# ---------- week 8 ----------
# post 1: owner's 2026 year-in-review report
img, d = base("2026 年度回顧", "你的毛孩奴隸年度報告出爐了", "both")
stats = [("4,382 次", "年度最常聽到的聲音：「喵」", "其中 4,100 次發生在凌晨"),
         ("「不要咬」", "年度最常說的一句話", "成功率 0%，狗聽成「繼續」"),
         ("NT$ 86,400", "年度花最多錢的項目：罐罐", "我的午餐預算只有它的零頭"),
         ("4.1 小時", "年度平均睡眠時間", "全國前 1%（從後面數）"),
         ("3 張", "相簿裡你自己的照片", "全部都是背景，有一張只拍到腳")]
y = 340
for big, l1, l2 in stats:
    d.rounded_rectangle([s(60), s(y), s(1020), s(y+140)], radius=s(26), fill=WHITE)
    d.rounded_rectangle([s(60), s(y), s(400), s(y+140)], radius=s(26), fill=SOFT)
    d.rectangle([s(370), s(y), s(400), s(y+140)], fill=SOFT)
    vtext(d, 0, y+70, big, font("Black", 40 if len(big) < 9 else 36), DARK, center=230)
    vtext(d, 428, y+48, l1, font("Bold", 31), DARK)
    vtext(d, 428, y+96, l2, font("Medium", 28), MUTED)
    y += 156
d.rounded_rectangle([s(60), s(1140), s(1020), s(1230)], radius=s(30), fill=DARK)
vtext(d, 0, 1185, "你的年度關鍵字：破產　明年預測：繼續破產", font("Black", 33), WHITE, center=540)
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post1_year_review.jpg"), quality=92)
print("p1")

# post 2: forensic report, the toilet-paper case
img, d = base("客廳命案鑑識報告", "案發時間：主人出門後 7 分鐘", "both")
rows = [("被害者", "一整捲衛生紙（得年 3 天）"),
        ("案發現場", "客廳、走廊、狗的嘴巴裡"),
        ("嫌疑犯 A", "狗：全身沾滿證物，搖尾巴認罪"),
        ("嫌疑犯 B", "貓：坐在現場正中央，堅稱路過"),
        ("關鍵證物", "監視器畫面：貓起頭，狗收尾"),
        ("鑑識結論", "共同犯案，分工明確，手法熟練")]
label_rows(d, rows, 340, 122, 250, 34, 34)
d.rounded_rectangle([s(60), s(1080), s(1020), s(1236)], radius=s(30), fill=DARK)
vtext(d, 0, 1128, "判決：主人有罪（沒收好衛生紙）", font("Black", 38), WHITE, center=540)
vtext(d, 0, 1190, "判賠新衛生紙一串、罐罐兩個，不得上訴", font("Bold", 30), (255, 210, 160), center=540)
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post2_tp_case.jpg"), quality=92)
print("p2")

# post 4: monthly subscription bill
img, d = base("本月訂閱扣款明細", "帳單寄件人：家裡那兩位", "both")
d.rounded_rectangle([s(60), s(340), s(1020), s(1236)], radius=s(26), fill=WHITE)
d.rounded_rectangle([s(60), s(340), s(1020), s(1236)], radius=s(26), outline=SOFT, width=s(6))
vtext(d, 100, 385, "方案名稱", font("Bold", 28), MUTED)
vtext(d, 0, 385, "訂閱人", font("Bold", 28), MUTED, center=760)
tw = d.textlength("金額", font=font("Bold", 28)) / S
vtext(d, 980 - tw, 385, "金額", font("Bold", 28), MUTED)
items = [("罐罐 Premium 無限吃到飽", "貓", "$3,200"),
         ("貓砂 年費無限包", "貓", "$890"),
         ("拆家 Pro（含拖鞋、沙發）", "狗", "$2,400"),
         ("獸醫 VIP 會員", "貓狗", "$4,600"),
         ("凌晨四點叫醒服務", "貓", "免費"),
         ("我自己的追劇會員", "我", "已取消")]
y = 410
for i, (name, who, amt) in enumerate(items):
    cy = y + 40
    vtext(d, 100, cy, name, font("Bold", 33), DARK)
    vtext(d, 0, cy, who, font("Black", 30), ORANGE, center=760)
    af = font("Black", 33)
    col = RED if amt == "已取消" else DARK
    tw = d.textlength(amt, font=af) / S
    vtext(d, 980 - tw, cy, amt, af, col)
    d.line([(s(95), s(y+84)), (s(985), s(y+84))], fill=(240, 228, 210), width=s(2))
    y += 84
vtext(d, 100, 960, "本月合計", font("Black", 38), DARK)
tw = d.textlength("$11,090", font=font("Black", 44)) / S
vtext(d, 980 - tw, 960, "$11,090", font("Black", 44), RED)
d.rounded_rectangle([s(95), s(1050), s(985), s(1210)], radius=s(30), fill=DARK)
vtext(d, 0, 1100, "取消訂閱：此功能不存在", font("Black", 42), WHITE, center=540)
vtext(d, 0, 1160, "＊合約期限：終身　＊自動續約，不另行通知", font("Bold", 29), (255, 210, 160), center=540)
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post4_subscriptions.jpg"), quality=92)
print("done")
