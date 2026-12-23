"""Larghezza delle scritte nelle 10 lingue, segni mancanti nei caratteri, contrasti. Dalla radice del repo. loc.json: Localizable.xcstrings di task/T-041-prova."""
import json
from PIL import ImageFont
F="ios/App/Fonts/"
S=json.load(open('/Volumes/SSD/Temp/NEAT/t042/giro/loc.json'))['strings']
fonts={'it':'Anton-Regular.ttf','ja':'DelaGothicOne-NEAT.ttf','ko':'BlackHanSans-NEAT.ttf','zh-Hans':'NotoSansSC-Black-NEAT.ttf','zh-Hant':'NotoSansTC-Black-NEAT.ttf'}
def fam(l): return fonts.get(l,'Anton-Regular.ttf')
class M:
    def __init__(s,f): s.f=ImageFont.truetype(F+f,60); s.n=bytes(s.f.getmask(chr(0x10FFFD))); s.c={}
    def __contains__(s,o):
        if o==32: return True
        if o not in s.c: s.c[o]=bytes(s.f.getmask(chr(o)))!=s.n
        return s.c[o]
cm={f:M(f) for f in set(fonts.values())}
def w(s,f,c): return ImageFont.truetype(F+f,200).getlength(s)*c/200
for k,c in (('home.steps.label',27),('home.steps.of',14.5),('top.jolly',18.5),('home.done.vo',12.5),('top.settings.vo',14)):
    for l,x in S[k]['localizations'].items():
        t=(x.get('stringUnit') or {}).get('value','').replace('%@','20.000'); f=fam(l)
        print(k,l,t,round(w(t,f,c)),'MANCANO '+''.join(sorted(set(ch for ch in t if ord(ch) not in cm[f]))) if any(ord(ch) not in cm[f] for ch in t) else '')
print(json.dumps(S['top.streak.vo']['localizations']['de'],ensure_ascii=False)[:500])
for n in ('5.053','12.480','100.240','20.000'): print(n,round(w(n,'Anton-Regular.ttf',80)))
def L(h):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)]; v=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def C(a,b): a,b=sorted((L(a),L(b)),reverse=True); return round((a+.05)/(b+.05),2)
P=dict(giorno=("#7DBE66","#5FA355","#FFF3DA"),sera=("#9BA05C","#7A834E","#FFE9C9"),notte=("#2B4470","#20345C","#C9D1EA"))
for l,(p,c,s) in P.items():
    print(l,'strada/rosso',C(s,"#E5231B"),'strada/colle',C(s,c),'rosso/colle',C("#E5231B",c),'ink/prato',C("#141414",p),'ink/colle',C("#141414",c),'tratteggio .38 su strada: ink pieno',C("#141414",s))
print('bianco/inchiostro',C("#FFFFFF","#141414"),'bianco/rosso capitolo',C("#FFFFFF","#C81B14"),'ink/carta',C("#141414","#FFFEF9"),'bianco/giallo',C("#FFFFFF","#FFB01F"),'ink/giallo',C("#141414","#FFB01F"),'bianco/arancio',C("#FFFFFF","#FFB52E"),'bianco/grigio jolly',C("#FFFFFF","#8E8A93"),'bianco/bandiera rossa',C("#FFFFFF","#E5231B"),'grigio retino/ink',C("#A9ACB8","#141414"),'ink su spento',C("#141414","#BFB9B4"))
