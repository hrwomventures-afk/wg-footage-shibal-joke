# Usage: python3 make_video.py IMG_6449.mp4 STOREFRONT.mov [OUT.mp4]
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess,sys,tempfile,os
food,shop=sys.argv[1:3]; out=sys.argv[3] if len(sys.argv)>3 else 'WARONG_BISTRO_tahun_baru.mp4'
W,H=1080,1920; T=tempfile.mkdtemp()
BOLD='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
F=ImageFont.truetype(BOLD,54)
EMO=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
heart=Image.new('RGBA',(140,130)); ImageDraw.Draw(heart).text((0,0),'❤',font=EMO,embedded_color=True)
heart=heart.crop(heart.getbbox()).resize((56,50))

def caption(text,path):
    lines=text.split('\n'); sh=Image.new('RGBA',(W,H)); tx=Image.new('RGBA',(W,H))
    a,b=ImageDraw.Draw(sh),ImageDraw.Draw(tx); y=1290-len(lines)*68/2
    for s in lines:
        h=s.endswith('❤'); s=s.rstrip('❤ ')
        w=F.getlength(s)+(70 if h else 0); x=(W-w)/2
        a.text((x,y+3),s,font=F,fill=(0,0,0,235),stroke_width=4,stroke_fill=(0,0,0,235))
        b.text((x,y),s,font=F,fill='white',stroke_width=1,stroke_fill=(40,40,40))
        if h: tx.alpha_composite(heart,(int(x+w-56),int(y+6)))
        y+=68
    im=sh.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(tx); im.save(path)

# shot: (clip, start, source length, screen length, zoom, x centre, y centre)
S=lambda c,s,l,d,z=1,x=.5,y=.5:(c,s,l,d,z,x,y)
scenes=[
 ('“Mak, esok tahun baru.\nMak nak apa?”',[S(food,0,2.0,2.4)]),
 ('“Taknak apa2. Esok semua\nanak mak free tak?”',[S(food,2.0,2.2,2.6)]),
 ('“Free kot. Kenapa?”',[S(shop,0,1.5,1.5)]),
 ('“Jom keluar breakfast sama2.',[S(shop,2.6,1.8,1.8,2.2,.38,.68)]),
 ('Dah lama mak tak makan dgn\nsemua anak mak sekali.”',[S(food,5.0,2.2,2.6)]),
 ('Dulu mak kena kejut kita sorang2\nutk bangun breakfast.',[S(food,7.2,2.4,2.8)]),
 ('Skrg mak kena check calendar\nsemua anak dulu.',[S(shop,.2,2.4,2.4,1.9,.5,.68)]),
 ('Kalau esok ada masa,\najaklah mak ayah keluar makan.',[S(shop,3.6,1.7,2.7,2.0,.62,.67)]),
 ('Kita mulakan tahun baru dgn orang2\nyg dah sayang kita sejak\ntahun pertama kita hidup. ❤',
   [S(food,3.4,1.7,2.0,1.35,.5,.6),S(food,8.0,1.7,2.0,1.35,.45,.6)]),
]
# HLG iPhone footage needs tone mapping to normal colour
HDR=('zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,'
     'zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=gamma=1.2:contrast=1.06:saturation=1.12,')
parts=[]
def enc(args,fc,d):
    p=f'{T}/{len(parts):02}.mov'; parts.append(p)
    subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{d:.3f}',
      '-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','pcm_s16le','-ar','48000','-ac','2',p],check=True)

for n,(text,shots) in enumerate(scenes):
    cap=f'{T}/c{n}.png'; caption(text,cap)
    for c,s,l,d,z,x,y in shots:
        v=(HDR if c==shop else '')+(f"crop=iw/{z}:ih/{z}:(iw-iw/{z})*{(x-.5/z)/(1-1/z) if z>1 else .5}:(ih-ih/{z})*{(y-.5/z)/(1-1/z) if z>1 else .5},")
        fc=(f'[0:v]{v}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,'
            f'setpts=PTS*{d/l},fps=30[b];[b][1:v]overlay[v];'
            f'[0:a:0]atempo={l/d},apad,afade=t=in:d=0.05,afade=t=out:st={d-.05}:d=0.05[a]')
        enc(['-ss',str(s),'-t',str(l),'-i',c,'-i',cap],fc,d)

end=Image.new('RGB',(W,H),'white'); e=ImageDraw.Draw(end); G=(20,20,20)
logo=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo.jpg')).convert('RGB')
logo=logo.point(lambda v:255 if v>232 else v).resize((760,760),Image.LANCZOS)
end.paste(logo,((W-760)//2,170))
def text(s,size,y): e.text((W/2,y),s,font=ImageFont.truetype(BOLD,size),fill=G,anchor='ma')
def icon(ch,s,size,y):
    im=Image.new('RGBA',(160,160)); ImageDraw.Draw(im).text((0,0),ch,font=EMO,embedded_color=True)
    im=im.crop(im.getbbox()); im.thumbnail((44,44))
    f=ImageFont.truetype(BOLD,size); x=int((W-f.getlength(s)-60)/2)
    end.paste(im,(x,y+2),im); e.text((x+60,y),s,font=f,fill=G)
e.line((490,950,590,950),fill=(238,126,30),width=6)
text('Jemputlah breakfast & lunch',52,1010); text('dkt Warong Bistro.',52,1078)
text('Kita buka macam biasa esok.',52,1170)
icon('\U0001F4CD','Warong Bistro, Taman Bukit Cheras',42,1310)
icon('\u23F0','Setiap hari, 7.30 pagi – 4 petang.',42,1390)
end.save(f'{T}/end.png')
enc(['-loop','1','-i',f'{T}/end.png','-f','lavfi','-i','anullsrc=r=48000:cl=stereo'],
    '[0:v]fps=30,fade=t=in:d=0.4:color=white[v];[1:a]anull[a]',5.0)

open(f'{T}/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{T}/l.txt','-c:v','copy',
  '-af','loudnorm=I=-20:TP=-2','-ar','48000','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
