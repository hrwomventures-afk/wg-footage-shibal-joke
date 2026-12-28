from PIL import Image,ImageDraw,ImageFont
import subprocess,glob
F=sorted(glob.glob('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'))[0]
W,H=1080,1920; Y=(255,204,0); WH=(255,255,255)
def font(s): return ImageFont.truetype(F,s)
def line(d,x,y,parts,f):
    for t,c in parts:
        d.text((x,y),t,font=f,fill=c,stroke_width=5,stroke_fill=(0,0,0)); x+=d.textlength(t,font=f)
def centre(d,y,parts,f):
    line(d,(W-sum(d.textlength(t,font=f) for t,_ in parts))/2,y,parts,f)
def img(n,fn):
    im=Image.new('RGBA',(W,H)); fn(ImageDraw.Draw(im)); im.save(n)
f=font(68)
img('hook.png',lambda d:(centre(d,240,[('IN ',WH),('2027',Y),(" I’M GOING FULL",WH)],f),centre(d,330,[('SHIBAL',Y)],f)))
words=['SUCCESSFUL','HOT','INDEPENDENT','BOUGIE','ATTRACTIVE','LEGENDARY']
def wl(k):
    def fn(d):
        for i,w in enumerate(words[:k]): line(d,230,250+i*108,[(w[0],Y),(w[1:],WH)],font(76))
    return fn
for k in range(1,7): img(f'w{k}.png',wl(k))
img('end.png',lambda d:(centre(d,690,[('Send this to someone who',WH)],f),centre(d,780,[('needs ',WH),('SHIBAL',Y),(' in ',WH),('2027',Y)],f)))
p='dl/Video_02_10_2026_%s.mov'
# (clip, start, length)
cuts=[('18_46_37',10.6,3.1),('6_04_46_PM',0.15,3.7),('19_14_52',3.6,1.67),('19_14_52',6.8,1.45),('6_08_23_PM',0.6,2.75),('7_07_49_PM',5.0,1.6)]
a=[];fc=''
for i,(c,s,l) in enumerate(cuts):
    a+=['-ss',str(s),'-t',str(l),'-i',p%c]
    fc+=f'[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[v{i}];'
fc+=''.join(f'[v{i}]' for i in range(6))+'concat=n=6:v=1[c0];'
ov=[('hook',0,3.1)]+[(f'w{k}',3.2+(k-1)*1.1,3.2+k*1.1 if k<6 else 9.97) for k in range(1,7)]+[('end',9.97,15)]
last='c0'
for j,(n,s,e) in enumerate(ov):
    a+=['-i',n+'.png']; fc+=f"[{last}][{6+j}:v]overlay=enable='gte(t,{s:.2f})*lt(t,{e:.2f})'[o{j}];"; last=f'o{j}'
subprocess.run(['ffmpeg','-v','error','-y',*a,'-filter_complex',fc.rstrip(';'),'-map',f'[{last}]','-an','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart','WG_2027_SHIBAL_v2.mp4'],check=True)
