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

# post 1: christmas gift exchange settlement
img, d = base("聖誕交換禮物", "結算表：我送出 $4,370，收到一堆罪證", "both")
d.rounded_rectangle([s(60), s(340), s(1020), s(1060)], radius=s(26), fill=WHITE)
d.rounded_rectangle([s(60), s(340), s(1020), s(1060)], radius=s(26), outline=SOFT, width=s(6))
section(d, 372, "我送牠們的", ORANGE)
y = items(d, 448, [("狗狗聖誕毛衣", "（穿三秒就脫掉）", "$690"),
                   ("貓咪聖誕帽", "（戴上當場翻臉）", "$350"),
                   ("自動逗貓棒", "（貓只玩它的盒子）", "$1,280"),
                   ("聖誕大餐罐 ×6", "（各吃一口）", "$2,050")])
section(d, y + 26, "牠們回送我的", MUTED)
items(d, y + 102, [("床上一團毛球", "（現做的，還溫溫的）", "無價"),
                   ("咬爛的拖鞋", "（左腳限定版）", "無價"),
                   ("凌晨三點叫醒服務", "（每天加贈）", "無價")])
bottom(d, "牠們說：禮輕情意重", "我說：我的禮不輕，我的錢包很輕")
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post1_gift_exchange.jpg"), quality=92)
print("p1")

# post 2: leaked pet group chat
img, d = base("毛孩群組對話外流", "群組：本宅管理委員會（3 人 → 2 人）", "both")
d.rounded_rectangle([s(60), s(340), s(1020), s(1066)], radius=s(26), fill=(238, 228, 214))
msgs = [("cat", "奴才晚餐晚了 12 分鐘，記警告一支"),
        ("dog", "我在門口等他 3 小時，還是好愛他"),
        ("cat", "提案：今晚 3 點開跑酷大會"),
        ("dog", "附議！順便把他的新拖鞋處理掉"),
        ("cat", "他剛發薪水，罐罐全面升級"),
        ("dog", "那他吃什麼？"),
        ("cat", "他有泡麵")]
y = 362
bf = font("Bold", 31)
for who, txt in msgs:
    E(d, 125, y + 44, 40, 40, WHITE)
    if who == "cat": cat(d, 125, y + 48, 0.42)
    else: dog(d, 125, y + 46, 0.45)
    vtext(d, 182, y + 14, "貓（委員長）" if who == "cat" else "狗（副委員長）", font("Bold", 20), MUTED)
    tw = d.textlength(txt, font=bf) / S
    d.rounded_rectangle([s(180), s(y + 30), s(180 + tw + 44), s(y + 84)], radius=s(22), fill=WHITE)
    vtext(d, 202, y + 57, txt, bf, DARK)
    y += 92
sf = font("Bold", 26)
st = "「主人」已被移出群組"
tw = d.textlength(st, font=sf) / S
d.rounded_rectangle([s(540 - tw/2 - 28), s(y + 4), s(540 + tw/2 + 28), s(y + 50)], radius=s(23), fill=(210, 195, 178))
vtext(d, 0, y + 27, st, sf, WHITE, center=540)
print("chat end y", y + 50)
bottom(d, "本宅重大決議，從來沒問過我", "但帳單永遠會 @我")
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post2_group_chat.jpg"), quality=92)
print("p2")

# post 4: 2027 new year wishes review
img, d = base("2027 新年願望審核", "審核委員：貓、狗（主人無投票權）", "cat")
wishes = [("存到十萬塊", False, "罐罐要全面升級"),
          ("每天睡滿 8 小時", False, "凌晨 4 點要開飯"),
          ("出國旅行一次", False, "你走了誰來鏟屎？"),
          ("買一張新沙發", False, "舊的還沒抓完"),
          ("談一場戀愛", False, "床上沒有位置了"),
          ("牠們健康快樂", True, "費用由申請人支付")]
y = 340
for wish, ok, why in wishes:
    d.rounded_rectangle([s(60), s(y), s(1020), s(y + 100)], radius=s(26), fill=WHITE)
    vtext(d, 95, y + 50, wish, font("Black", 34), DARK)
    col = GREEN if ok else RED
    d.rounded_rectangle([s(470), s(y + 24), s(580), s(y + 76)], radius=s(14), outline=col, width=s(4))
    vtext(d, 0, y + 50, "核准" if ok else "駁回", font("Black", 30), col, center=525)
    vtext(d, 605, y + 50, why, font("Bold", 30), DARK if ok else MUTED)
    y += 120
print("wish end", y)
bottom(d, "核准率：16.7%", "唯一過的那條，受益人也是牠們")
img.resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, "post4_new_year_wishes.jpg"), quality=92)
print("done")
