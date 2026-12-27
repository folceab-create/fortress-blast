#!/usr/bin/env python3
"""キャラの部品の元絵と、ゲームに入れる軽い版。

art_src/tanks/<セット>/<部品>.webp が元絵（縮める前の、そのままのファイル）。ゲームは読み込まない。
scale.json は、ゲームでいちばん大きく描かれるときの大きさから決めた縮小率。

  python3 art_src/build.py          元絵から軽い版を作り直して index.html に入れる
  python3 art_src/build.py --orig   index.html を元絵のままの大きさに戻す

絵を差し替えるときは元絵のファイルを同じ大きさで置き換えて、上の1行目を実行する。Pillow が必要。
"""
import base64,io,json,os,re,sys
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));H=os.path.join(A,'..','index.html')
s=open(H,encoding='utf-8').read();SC=json.load(open(os.path.join(A,'scale.json')));orig='--orig' in sys.argv
full={};a=b=pa=pb=0
def small(p,k):
    im=Image.open(p).convert('RGBA');w,h=im.size
    q=im.convert('RGBa').resize((max(1,round(w*k)),max(1,round(h*k))),Image.LANCZOS).convert('RGBA');f=io.BytesIO();q.save(f,'WEBP',quality=82,alpha_quality=90,method=6);return f.getvalue(),q.size
for st in sorted(SC):
    i=re.search(r"const "+st+r"=\(\(\)=>\{const (?:A=artSet\.call\('"+st+r"',|D=)\{",s).end();j=s.index('}',i);D=s[i:j]
    for k,sc in SC[st].items():
        p=os.path.join(A,'tanks',st,k+'.webp');raw=open(p,'rb').read();size=Image.open(p).size;out,o=raw,size
        if sc<1 and not orig:
            q,z=small(p,sc)
            if len(q)<len(raw)*.95:out,o=q,z;full.setdefault(st,{})[k]=list(size)
        D,n=re.subn(r'("'+re.escape(k)+r'": ?")data:image/webp;base64,[A-Za-z0-9+/=]+',lambda m:m[1]+'data:image/webp;base64,'+base64.b64encode(out).decode(),D);assert n==1,(st,k,n)
        a+=len(raw);b+=len(out);pa+=size[0]*size[1];pb+=o[0]*o[1]
    s=s[:i]+D+s[j:]
s,n=re.subn(r'const FULL=\{.*?\};',lambda m:'const FULL='+json.dumps(full,separators=(',',':'))+';',s,count=1);assert n==1
open(H,'w',encoding='utf-8').write(s);print(f'parts {a//1024} -> {b//1024} KB, unpacked {pa*4/1e6:.0f} -> {pb*4/1e6:.0f} MB, index.html {len(s.encode())/1e6:.2f} MB')
