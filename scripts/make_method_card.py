"""数字の選び方カード(7視点)。使い方: python3 scripts/make_method_card.py <次回の回号> <曜日: 月|木>"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
N = int(sys.argv[1]); WD = sys.argv[2]; p = json.load(open(f"data/picks/{N}.json"))
W, H = 1080, 1920; FD = "/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc"; F = lambda w, s: ImageFont.truetype(FD.format(w), s)
BG = (10, 14, 30); GOLD = (240, 190, 90); WHITE = (245, 247, 252); GR = (150, 158, 180); BLUE = (90, 160, 230); CB = (26, 32, 58)
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
def ct(y, t, fn, fill):
    b = d.textbbox((0, 0), t, font=fn); d.text((W/2-(b[2]-b[0])/2, y), t, font=fn, fill=fill)
ct(130, "数字の選び方", F("Bold", 84), WHITE)
ct(260, "第1回〜第%d回の当選結果 + セット球(A〜J)" % p["draws"], F("Medium", 36), BLUE)
rows = ["よく出る数字(全回・直近)", "前回の当選数字の、次に出やすい数字", "②と一緒によく出る数字",
        "次に使われそうなセット球", "そのセット球でよく出る数字", "⑤と一緒によく出る数字", "%s曜の回の数字の傾向" % WD]
for i, t in enumerate(rows):
    y = 360 + i * 140
    d.rounded_rectangle([60, y, W-60, y+112], radius=22, fill=CB, outline=(60, 70, 110), width=2)
    cx, cy = 130, y+56; d.ellipse([cx-36, cy-36, cx+36, cy+36], fill=GOLD)
    n = str(i+1); b = d.textbbox((0, 0), n, font=F("Bold", 44)); d.text((cx-(b[2]-b[0])/2, cy-(b[3]-b[1])/2-b[1]), n, font=F("Bold", 44), fill=(20, 20, 30))
    d.text((200, y+28), t, font=F("Bold", 40), fill=WHITE)
d.rounded_rectangle([60, 1370, W-60, 1580], radius=26, fill=(30, 24, 20), outline=(120, 90, 50), width=3)
ct(1400, "7つを同じ重みで合わせて", F("Bold", 50), GOLD)
ct(1480, "抽選して6個を選びます", F("Bold", 50), GOLD)
ct(1640, "当てる方法ではありません。確率はどの6数字でも同じ", F("Medium", 32), GR)
ct(1830, "AI×LOTTO LAB", F("Regular", 26), GR)
im.save(f"cards/method_{N}.png")
