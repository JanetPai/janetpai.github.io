"""步驟 4：把作品頁下半部的長圖，依段落之間的空白切成一段一段（存成 png 給步驟 5 用）。
用法：python 4_split_sections.py <頁面圖資料夾> <步驟3的圖資料夾> <輸出資料夾>"""
import sys, os, glob
import numpy as np
from PIL import Image
F, HID, O = sys.argv[1], sys.argv[2], sys.argv[3]
K=1.5; X0,X1=int(320*K),int(1600*K); BG=np.array([242,241,235])
def tall(n):
    im=Image.open(f"{F}/p{n}.png").convert("RGB")
    if n==5: return im.crop((X0,int(2110*K),X1,int((4195+40)*K)))
    end={2:9058,3:6974,4:8363}[n]
    parts=[im.crop((X0,int(2110*K),X1,4239)), Image.new("RGB",(X1-X0,4268-4239),(242,241,235)),
           Image.open(f"{HID}/p{n}.png").convert("RGB").crop((0,98,1920,1080)),
           im.crop((X0,5250,X1,int((end+40)*K)))]
    t=Image.new("RGB",(X1-X0,sum(p.height for p in parts))); y=0
    for p in parts: t.paste(p,(0,y)); y+=p.height
    return t
for n,s in [(2,"laijia"),(3,"jimao"),(4,"wenwen-investor"),(5,"wenwen-borrower")]:
    t=tall(n); a=np.asarray(t).astype(int)
    isbg=(np.abs(a-BG).sum(2)<10).all(1)
    # 背景空白帶（≥45px）的中間當作切點
    cuts=[0]; y=0; H=len(isbg)
    while y<H:
        if isbg[y]:
            s0=y
            while y<H and isbg[y]: y+=1
            if y-s0>=45 and s0>0 and y<H: cuts.append((s0+y)//2)
        y+=1
    cuts.append(H)
    segs=[(cuts[i],cuts[i+1]) for i in range(len(cuts)-1)]
    # 太矮的段落（例如段落標題）和下一段合併
    merged=[]
    for a0,b0 in segs:
        if merged and (merged[-1][1]-merged[-1][0])<420: merged[-1]=(merged[-1][0],b0)
        else: merged.append((a0,b0))
    if len(merged)>1 and merged[-1][1]-merged[-1][0]<420: merged[-2]=(merged[-2][0],merged[-1][1]); merged.pop()
    for i,(a0,b0) in enumerate(merged):
        t.crop((0,a0,t.width,b0)).save(f"{O}/{s}-{i+1:02d}.png")
    print(s,[b-a for a,b in merged])
