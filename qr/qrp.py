import segno
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
HERE=os.path.dirname(os.path.abspath(__file__))
A=os.path.join(HERE,'..','site')+'/'
URL='https://claude.ai/artifact/E7tKDBkYuJ9MoA5acGsGMp'
W,H=1200,2200
BG=(34,24,16);GOLD=(201,163,103);GOLD2=(233,207,156);CREAM=(250,244,234);BR=(43,30,20)
fs=lambda f,s:ImageFont.truetype('/usr/share/fonts/truetype/'+f,s)
SERB='dejavu/DejaVuSerif-Bold.ttf';SER='dejavu/DejaVuSerif.ttf';SANS='dejavu/DejaVuSans.ttf';SANSB='dejavu/DejaVuSans-Bold.ttf';ITA='freefont/FreeSerifItalic.ttf'
im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
# banner
hb=620
hero=Image.open(A+'img/hero.jpg').convert('RGB')
r=max(W/hero.width,hb/hero.height);hero=hero.resize((int(hero.width*r)+1,int(hero.height*r)+1))
x0=(hero.width-W)//2;y0=int((hero.height-hb)*0.75);hero=hero.crop((x0,y0,x0+W,y0+hb))
grad=Image.new('L',(1,hb));[grad.putpixel((0,y),int(max(150-260*y/hb,0)+min(255,40+215*(y/hb)**1.6))) for y in range(hb)]
shade=Image.new('RGB',(W,hb),BG);hero=Image.composite(shade,hero,grad.resize((W,hb)))
im.paste(hero,(0,0))
def ct(y,t,f,c,sp=0):
  w=d.textlength(t,font=f)+sp*(len(t)-1);x=(W-w)/2
  if sp:
    for ch in t: d.text((x,y),ch,font=f,fill=c);x+=d.textlength(ch,font=f)+sp
  else: d.text((x,y),t,font=f,fill=c)
sh=Image.new('L',(W,300),0);ImageDraw.Draw(sh).rounded_rectangle([200,50,W-200,230],90,fill=150);sh=sh.filter(ImageFilter.GaussianBlur(40));im.paste(Image.new('RGB',(W,300),BG),(0,0),sh);d=ImageDraw.Draw(im)
ct(70,'TARA MAISON',fs(SERB,74),GOLD2,sp=10)
ct(165,'Di sản giữa lòng Mỹ Đình',fs(ITA,46),CREAM)
d.line([(W/2-120,240),(W/2+120,240)],fill=GOLD,width=2)
# avatar
av=Image.open(A+'avatar.webp').convert('RGB').crop((268,0,768,500))
S=300;av=av.resize((S,S),Image.LANCZOS)
m=Image.new('L',(S*4,S*4),0);ImageDraw.Draw(m).ellipse([0,0,S*4,S*4],fill=255);m=m.resize((S,S),Image.LANCZOS)
cy=470;cx=W//2
ring=Image.new('L',((S+24)*4,)*2,0);ImageDraw.Draw(ring).ellipse([0,0,(S+24)*4,(S+24)*4],fill=255);ring=ring.resize((S+24,S+24),Image.LANCZOS)
im.paste(Image.new('RGB',(S+24,S+24),GOLD),(cx-(S+24)//2,cy-(S+24)//2),ring)
im.paste(av,(cx-S//2,cy-S//2),m)
y=cy+S//2+40
ct(y,'Hà Biên Thùy',fs(SERB,72),CREAM);y+=95
ct(y,'QUẢN LÝ DỰ ÁN · TARA MAISON',fs(SANSB,28),GOLD,sp=3);y+=50
ct(y,'Chuyên nghiệp · Tận tâm · Minh bạch',fs(ITA,36),GOLD2);y+=80
# QR card
q=segno.make(URL,error='h');mat=[list(r) for r in q.matrix];n=len(mat)
mod=20;qs=n*mod;pad=40;cw=qs+pad*2
card=Image.new('RGBA',(cw*3,cw*3),(0,0,0,0));cd=ImageDraw.Draw(card)
cd.rounded_rectangle([0,0,cw*3-1,cw*3-1],60*3,fill=CREAM)
M=mod*3;o=pad*3
def finder(r,c):return (r<7 and c<7) or (r<7 and c>=n-7) or (r>=n-7 and c<7)
cc=n//2;hole=7
for r_ in range(n):
  for c_ in range(n):
    if mat[r_][c_] and not finder(r_,c_) and not (abs(r_-cc)<=hole//2+0 and abs(c_-cc)<=hole//2+0):
      x=o+c_*M;y2=o+r_*M;cd.rounded_rectangle([x+3,y2+3,x+M-3,y2+M-3],M*0.42,fill=BR)
for (r_,c_) in [(0,0),(0,n-7),(n-7,0)]:
  x=o+c_*M;y2=o+r_*M
  cd.rounded_rectangle([x,y2,x+7*M,y2+7*M],2.2*M,fill=BR)
  cd.rounded_rectangle([x+M,y2+M,x+6*M,y2+6*M],1.6*M,fill=CREAM)
  cd.rounded_rectangle([x+2*M,y2+2*M,x+5*M,y2+5*M],1*M,fill=GOLD)
# center badge
bx=o+(cc-hole//2)*M;by=bx;bs=hole*M
cd.ellipse([bx+M*0.3,by+M*0.3,bx+bs-M*0.3,by+bs-M*0.3],fill=BR)
cd.ellipse([bx+M*0.75,by+M*0.75,bx+bs-M*0.75,by+bs-M*0.75],outline=GOLD,width=8)
f=fs(SERB,int(bs*0.36));t='TM';tw=cd.textlength(t,font=f);bb=cd.textbbox((0,0),t,font=f)
cd.text((bx+bs/2-tw/2,by+bs/2-(bb[3]+bb[1])/2),t,font=f,fill=GOLD2)
card=card.resize((cw,cw),Image.LANCZOS)
# glow
gl=Image.new('RGBA',(cw+80,cw+80),(0,0,0,0));ImageDraw.Draw(gl).rounded_rectangle([40,40,cw+40,cw+40],60,fill=(201,163,103,90));gl=gl.filter(ImageFilter.GaussianBlur(22))
qx=(W-cw)//2;qy=y
im.paste(gl,(qx-40,qy-40),gl);im.paste(card,(qx,qy),card)
d=ImageDraw.Draw(im)
y=qy+cw+45
ct(y,'Quét mã xem bảng giá · mặt bằng · chính sách',fs(SANS,32),CREAM);y+=70
# phone pill
f=fs(SANSB,40);t='Hotline / Zalo  0988 037 799';tw=d.textlength(t,font=f)
d.rounded_rectangle([(W-tw)/2-40,y-14,(W+tw)/2+40,y+62],38,outline=GOLD,width=3)
d.text(((W-tw)/2,y),t,font=f,fill=GOLD2);y+=110
d.rectangle([0,H-14,W,H],fill=GOLD)
im=im.crop((0,0,W,min(H,y+20)))
im2=Image.new('RGB',(W,im.height+14),BG);im2.paste(im,(0,0));ImageDraw.Draw(im2).rectangle([0,im2.height-14,W,im2.height],fill=GOLD)
im2.save(os.path.join(HERE,'tara-maison-qr-ha-bien-thuy.png'));print(im2.size)
