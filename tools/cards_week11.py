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

# ---------- week 10 ----------
def section(d, y, label, col):
    f = font("Black", 34)
    tw = d.textlength(label, font=f) / S
    d.rounded_rectangle([s(95), s(y), s(95 + tw + 56), s(y + 62)], radius=s(31), fill=col)
    vtext(d, 123, y + 31, label, f, WHITE)

def items(d, y, rows):
    for name, note, price in rows:
        vtext(d, 100, y + 30, name, font("Bold", 33), DARK)
        nx = 100 + d.textlength(name, font=font("Bold", 33)) / S + 14
        vtext(d, nx, y + 32, note, font("Medium", 26), MUTED)
        rtext(d, 980, y + 30, price, font("Black", 33), DARK)
        d.line([(s(95), s(y + 66)), (s(985), s(y + 66))], fill=(240, 228, 210), width=s(2))
        y += 72
    return y

def bottom(d, a, b):
    d.rounded_rectangle([s(60), s(1086), s(1020), s(1236)], radius=s(30), fill=DARK)
    vtext(d, 0, 1134, a, font("Black", 40), WHITE, center=540)
    vtext(d, 0, 1192, b, font("Bold", 30), (255, 210, 160), center=540)

# ---------- week 11 ----------
BAR_BG = (240, 228, 210)

# post 1: year-end life progress bars
img, d = base("年底人生進度條", "2026 只剩 9 天，系統結算中", "both")
bars = [("存款目標", 4, "4%", ORANGE, ""),
        ("睡眠 KPI", 31, "31%", ORANGE, ""),
        ("社交生活", 2, "2%", ORANGE, ""),
        ("黑衣服上的貓毛", 100, "100%", GREEN, "已達標"),
        ("狗拆家工程", 87, "87%", GREEN, "預計年底完工"),
        ("罐罐庫存", 100, "100%", GREEN, "牠們的")]
y = 340
for name, pct, lab, col, note in bars:
    d.rounded_rectangle([s(60), s(y), s(1020), s(y + 112)], radius=s(26), fill=WHITE)
    vtext(d, 95, y + 34, name, font("Black", 32), DARK)
    if note:
        nx = 95 + d.textlength(name, font=font("Black", 32)) / S + 16
        vtext(d, nx, y + 36, "（" + note + "）", font("Bold", 24), MUTED)
    rtext(d, 985, y + 34, lab, font("Black", 32), col)
    d.rounded_rectangle([s(95), s(y + 66), s(985), s(y + 90)], radius=s(12), fill=BAR_BG)
    w = max(24, 890 * pct / 100)
    d.rounded_rectangle([s(95), s(y + 66), s(95 + w), s(y + 90)], radius=s(12), fill=col)
    y += 124
print("bars end", y)
bottom(d, "唯一達標的，都不是我的目標", "2027 年目標：同上，請自動續約")
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post1_progress_bars.jpg"), quality=92)
print("p1")

# post 2: cat's letter to Santa
img, d = base("致聖誕老人的信", "代筆：貓｜郵資：主人付", "cat")
PAPER = (255, 252, 244)
d.rounded_rectangle([s(60), s(340), s(1020), s(1066)], radius=s(26), fill=PAPER)
for yy in range(442, 1030, 62):
    d.line([(s(100), s(yy)), (s(980), s(yy))], fill=(245, 225, 200), width=s(2))
lines = [("親愛的聖誕老人：", "Black", DARK),
         ("今年我很乖，只打破 3 個杯子、抓爛 1 張沙發。", "Bold", DARK),
         ("我想要的禮物如下：", "Bold", DARK),
         ("① 一整箱頂級罐罐（不要雞肉口味）", "Bold", DARK),
         ("② 一個比你的雪橇還大的紙箱", "Bold", DARK),
         ("③ 一個更有錢的奴才", "Black", RED),
         ("現在這個不用回收，留著開罐頭就好。", "Bold", DARK),
         ("P.S. 狗也寫了一封，內容是「球」，寫了 47 遍。", "Medium", MUTED),
         ("　　　請不用理牠。", "Medium", MUTED),
         ("—— 本宅唯一的主人　貓", "Black", DARK)]
y = 380
for txt, w, col in lines:
    f = font(w, 31)
    if txt.startswith("——"):
        rtext(d, 980, y + 31, txt, f, col)
    else:
        vtext(d, 100, y + 31, txt, f, col)
    y += 62
print("letter end", y)
paw(d, 920, 400, 0.8, (245, 166, 80))
bottom(d, "聖誕老人回覆：已讀", "第 ③ 項缺貨，罐罐帳單已轉寄給現任奴才")
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post2_santa_letter.jpg"), quality=92)
print("p2")

# post 4: year-end clean-up / resolutions? -> 2026 receipts: "年度最佳員工" awards
img, d = base("本宅 2026 頒獎典禮", "評審：貓、狗｜主人僅負責出錢買獎盃", "both")
awards = [("最佳破壞獎", "狗", "全年拆除拖鞋 11 雙"),
          ("最佳演技獎", "貓", "吃飽了還裝三天沒吃"),
          ("最佳音效獎", "狗", "對空氣吠了 300 小時"),
          ("終身成就獎", "貓", "讓一個人類心甘情願破產"),
          ("最佳臨演獎", "主人", "全年出鏡 0 次，負責付錢")]
y = 340
for prize, who, why in awards:
    last = who == "主人"
    d.rounded_rectangle([s(60), s(y), s(1020), s(y + 128)], radius=s(26), fill=SOFT if last else WHITE)
    E(d, 128, y + 64, 44, 44, ORANGE if not last else MUTED)
    star(d, 128, y + 62, 28, WHITE)
    vtext(d, 200, y + 40, prize, font("Black", 34), DARK)
    vtext(d, 200, y + 92, why, font("Bold", 28), MUTED if not last else DARK)
    tag = "得主：" + who
    tf = font("Black", 28)
    tw = d.textlength(tag, font=tf) / S
    col = RED if last else GREEN
    d.rounded_rectangle([s(985 - tw - 40), s(y + 40), s(985), s(y + 88)], radius=s(24), fill=col)
    vtext(d, 985 - tw - 20, y + 64, tag, tf, WHITE)
    y += 146
print("awards end", y)
bottom(d, "感謝主人，沒有你就沒有這些獎", "獎盃錢，一樣由你支付")
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post4_awards.jpg"), quality=92)
print("done")
