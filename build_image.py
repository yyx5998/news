from PIL import Image, ImageDraw, ImageFont
import textwrap

W=H=1024
img=Image.new("RGB",(W,H),"white")
d=ImageDraw.Draw(img)
def font(name,size):
    p={"serif":"/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
       "serif_r":"/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
       "sans":"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
       "sans_r":"/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"}[name]
    return ImageFont.truetype(p,size)
def wrap(text, f, maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def draw_text(x,y,text,f,fill="black",maxw=None,leading=None):
    if maxw is None:
        d.text((x,y),text,font=f,fill=fill); return y+f.size
    lines=wrap(text,f,maxw); lh=leading or int(f.size*1.25)
    for ln in lines:
        d.text((x,y),ln,font=f,fill=fill); y+=lh
    return y

# header
d.rectangle([0,0,W,118],fill="#0b1f3a")
d.text((28,18),"THE WORLD IN ONE DAY",font=font("serif",54),fill="white")
d.text((28,82),"THURSDAY  •  3 DECEMBER 2026  •  SIX STORIES, ONE PAGE",font=font("sans",20),fill="#ffd166")
d.rectangle([0,118,W,124],fill="#c1121f")

# lead story
d.rectangle([24,140,1000,432],outline="#0b1f3a",width=3)
d.rectangle([24,140,1000,182],fill="#c1121f")
d.text((40,148),"LEAD  •  UKRAINE",font=font("sans",20),fill="white")
y=draw_text(40,196,"KYIV HIT BY DRONE SWARM",font("serif",44),"#0b1f3a",maxw=940)
y=draw_text(40,y+6,"Russian Shahed drones strike Kyiv's historic centre — 17 people killed across Ukraine, 8 in Kyiv; a drone explodes outside the German embassy, shattering its windows. Six more die at a crowded bus station in Kharkiv.",font("sans_r",24),"#222222",maxw=940,leading=32)
d.text((40,392),"Zelensky: “All day today, the Russians have been terrorising Kyiv.”  •  No embassy staff hurt.",font=font("sans",18),fill="#c1121f")

cards=[
 ("2","UNITED STATES","SENATE PASSES EPSTEIN FILES BILL","Unanimous vote sends the Epstein Files Transparency Act II to President Trump. The House passed it 419–4 a day earlier.", "#0b1f3a"),
 ("3","AFRICA  •  ATLANTIC","224 DEAD AS MIGRANT BOAT SINKS","A boat carrying 395 people from Senegal to Spain's Canary Islands capsizes off Mauritania. Only 171 survive.", "#0b5394"),
 ("4","CHINA  •  NORTH KOREA","KIM AND XI PLEDGE CLOSER TIES","Kim Jong Un's first state visit to China since 1982 ends in Tianjin. The leaders vow joint defence of sovereignty and deeper trade.", "#2a7a3b"),
 ("5","TECH  •  WASHINGTON","NVIDIA CHIEF FACES SENATE","Jensen Huang testifies publicly on 3 December over AI-chip exports. He admitted some Nvidia chips reached China.", "#7b2d8b"),
 ("6","BUSINESS","BUFFETT, THE ORACLE, DIES AT 96","Warren Buffett dies at 96 after leading Berkshire Hathaway for six decades. Tributes pour in; Berkshire shares edge up.", "#8a5a00"),
]
# grid: 3 on first row, 2 + also-today on second? Use 3+2 with wider bottom cards
positions=[(24,448,486,690),(538,448,1000,690),(24,706,486,948)]
# Actually do 5 cards: row1 3? width too narrow. Use 2 cols x 3 rows? Height: 448-948 = 500, 2 rows insufficient for 5.
# Layout: row1: cards 0,1 side by side (448-690), row2: cards 2,3 (706-948)?? that's 4, need 5th.
# Instead: 3 columns top row (448-660), 2 columns bottom row (676-948) wider
positions=[(24,448,340,668),(354,448,670,668),(684,448,1000,668),(24,684,486,948),(538,684,1000,948)]
for (x0,y0,x1,y1), (num,tag,head,body,color) in zip(positions,cards):
    d.rectangle([x0,y0,x1,y1],outline=color,width=3)
    d.rectangle([x0,y0,x1,y0+34],fill=color)
    d.text((x0+12,y0+6),f"{num}  •  {tag}",font=font("sans",15),fill="white")
    yy=draw_text(x0+12,y0+46,head,font("sans",22),color,maxw=x1-x0-24,leading=27)
    draw_text(x0+12,yy+8,body,font("sans_r",17),"#222222",maxw=x1-x0-24,leading=22)

d.text((24,968),"Sources checked 3 Dec 2026: Reuters • CNN • BBC • KCNA / Xinhua • US Senate • Berkshire Hathaway  •  Entry: news-image-20261203, make.fun",font=font("sans_r",13),fill="#555555")
img.save("/home/hatch/workspace/goals/make-fun/files/news-image-20261203/entry.png",optimize=True)
print("saved")
