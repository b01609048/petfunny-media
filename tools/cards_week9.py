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

# ---------- week 9 ----------
GREEN = (90, 150, 95)

def rtext(d, xr, cy, txt, f, col):
    tw = d.textlength(txt, font=f) / S
    vtext(d, xr - tw, cy, txt, f, col)

# post 1: the dog's job resume
img, d = base("求職履歷：狗", "應徵職位：看門犬（自己投的）", "dog")
d.rounded_rectangle([s(60), s(340), s(1020), s(610)], radius=s(26), fill=WHITE)
E(d, 200, 475, 105, 105, SOFT)
dog(d, 200, 480, 1.05)
info = [("姓名", "豆豆"), ("年齡", "3 歲（心智 3 個月）"), ("期望薪資", "罐頭吃到飽，不接受議價"), ("可到職日", "吃飽以後，睡醒之前")]
y = 392
for k, v in info:
    vtext(d, 345, y, k, font("Bold", 28), MUTED)
    vtext(d, 485, y, v, font("Bold", 32), DARK)
    y += 62
rows = [("專長", "對快遞員連續狂吠 40 分鐘"),
        ("實戰經驗", "陌生人進門，主動帶路還搖尾巴"),
        ("證照", "「坐下」初級（成功率 30%）"),
        ("離職原因", "前職「看守拖鞋」，把拖鞋吃了")]
label_rows(d, rows, 636, 112, 220, 34, 33)
d.rounded_rectangle([s(60), s(1092), s(1020), s(1236)], radius=s(30), fill=DARK)
vtext(d, 0, 1138, "面試結果：錄取", font("Black", 40), WHITE, center=540)
vtext(d, 0, 1194, "薪水由主人支付，但主人沒有面試權", font("Bold", 30), (255, 210, 160), center=540)
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post1_dog_resume.jpg"), quality=92)
print("p1")

# post 2: today's menu at home
img, d = base("本宅今日菜單", "主廚：我　顧客：牠們　買單：也是我", "both")
d.rounded_rectangle([s(60), s(340), s(1020), s(1060)], radius=s(26), fill=WHITE)
d.rounded_rectangle([s(60), s(340), s(1020), s(1060)], radius=s(26), outline=SOFT, width=s(6))
def section(y, label, col):
    f = font("Black", 34)
    tw = d.textlength(label, font=f) / S
    d.rounded_rectangle([s(95), s(y), s(95 + tw + 56), s(y + 62)], radius=s(31), fill=col)
    vtext(d, 123, y + 31, label, f, WHITE)
def items(y, rows):
    for name, note, price in rows:
        vtext(d, 100, y + 30, name, font("Bold", 33), DARK)
        nx = 100 + d.textlength(name, font=font("Bold", 33)) / S + 14
        vtext(d, nx, y + 32, note, font("Medium", 26), MUTED)
        rtext(d, 980, y + 30, price, font("Black", 33), DARK)
        d.line([(s(95), s(y + 66)), (s(985), s(y + 66))], fill=(240, 228, 210), width=s(2))
        y += 72
    return y
section(372, "主子套餐", ORANGE)
y = items(448, [("鮪魚慕斯主食罐", "（主菜）", "$85"),
                ("凍乾雞胸", "（聞一下就不吃了）", "$120"),
                ("牛肉潔牙骨", "（狗加點，三秒吞完）", "$150"),
                ("活水飲水機", "（還要附三種碗）", "$1,290")])
section(y + 26, "奴才套餐", MUTED)
items(y + 102, [("白飯淋醬油", "（主菜兼配菜）", "$10"),
                ("昨天的便當", "（加熱第二次）", "$0"),
                ("甜點：看牠們吃", "（無限供應）", "$0")])
d.rounded_rectangle([s(60), s(1086), s(1020), s(1236)], radius=s(30), fill=DARK)
vtext(d, 0, 1134, "本店不接受奴才點餐", font("Black", 40), WHITE, center=540)
vtext(d, 0, 1192, "奴才只負責：煮、端、洗碗、刷卡", font("Bold", 30), (255, 210, 160), center=540)
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post2_menu.jpg"), quality=92)
print("p2")

# post 4: receipt lottery
img, d = base("發票對獎結果", "本期我的發票，全部來自寵物店", "cat")
d.rounded_rectangle([s(60), s(340), s(1020), s(1060)], radius=s(26), fill=WHITE)
d.rounded_rectangle([s(60), s(340), s(1020), s(1060)], radius=s(26), outline=SOFT, width=s(6))
vtext(d, 100, 385, "消費內容", font("Bold", 28), MUTED)
rtext(d, 790, 385, "金額", font("Bold", 28), MUTED)
rtext(d, 980, 385, "結果", font("Bold", 28), MUTED)
rec = [("罐罐 24 罐", "$1,680", "沒中"),
       ("動物醫院（只剪指甲）", "$600", "沒中"),
       ("貓砂一箱", "$890", "沒中"),
       ("狗零食家庭號", "$450", "沒中"),
       ("貓跳台（貓不用）", "$2,400", "沒中"),
       ("臨時補貨罐罐 1 罐", "$45", "中 200")]
y = 410
for name, amt, res in rec:
    cy = y + 40
    vtext(d, 100, cy, name, font("Bold", 33), DARK)
    rtext(d, 790, cy, amt, font("Black", 33), DARK)
    rtext(d, 980, cy, res, font("Black", 33), GREEN if res.startswith("中") else (200, 185, 165))
    d.line([(s(95), s(y + 84)), (s(985), s(y + 84))], fill=(240, 228, 210), width=s(2))
    y += 84
vtext(d, 100, 965, "本期消費", font("Black", 36), DARK)
rtext(d, 790, 965, "$6,065", font("Black", 40), RED)
rtext(d, 980, 965, "+$200", font("Black", 40), GREEN)
vtext(d, 100, 1020, "投資報酬率：-96.7%", font("Bold", 28), MUTED)
d.rounded_rectangle([s(60), s(1086), s(1020), s(1236)], radius=s(30), fill=DARK)
vtext(d, 0, 1134, "獎金已兌換：罐罐四罐", font("Black", 40), WHITE, center=540)
vtext(d, 0, 1192, "今年唯一中的獎，也被牠們吃掉了", font("Bold", 30), (255, 210, 160), center=540)
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post4_receipt_lottery.jpg"), quality=92)
print("done")
