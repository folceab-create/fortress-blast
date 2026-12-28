# python3 -I tone_img.py srcdir outdir : the painted rooms (one drives past them) lose colour and contrast. The untouched pictures stay in art_src/rooms
import sys;from PIL import Image;import numpy as np
S,O=sys.argv[1:3]
K={'city_a':((44,40,66),.40,.30),'city_b':((44,40,66),.40,.30),'city_c':((40,44,70),.42,.30),'city_d':((62,60,92),.46,.38),'city_u':((38,42,64),.44,.30),'castle_lo':((42,32,40),.40,.32),'castle_up':((42,32,40),.36,.28)}
for k,(c,m,s) in K.items():
    im=Image.open(f'{S}/{k}.webp').convert('RGBA');a=np.asarray(im).astype(np.float32);rgb=a[...,:3];l=(rgb@np.array([.3,.59,.11],np.float32))[...,None]
    # lamps, screens and flames keep some of their light
    g=np.clip((rgb.max(-1,keepdims=True)-215)/40,0,1)*np.clip((rgb.max(-1,keepdims=True)-rgb.min(-1,keepdims=True)-70)/80,0,1)*.45
    t=(rgb*(1-s)+l*s)*(1-m)+np.array(c,np.float32)*m;rgb=rgb*g+t*(1-g);a[...,:3]=np.clip(rgb,0,255)
    Image.fromarray(a.astype(np.uint8),'RGBA').save(f'{O}/{k}.webp',quality=86,alpha_quality=90,method=6)
