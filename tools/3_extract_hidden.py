"""步驟 3：PDF 第 2–4 頁中段有一條多餘的頁尾蓋住內容，這裡直接從 PDF 取出底下被蓋住的原圖。
用法：python 3_extract_hidden.py <PDF> <輸出資料夾>"""
import pymupdf, sys
doc=pymupdf.open(sys.argv[1])
for n in [1,2,3]:
    pg=doc[n]
    for info in pg.get_image_info(xrefs=True):
        r=pymupdf.Rect(info["bbox"])
        if abs(r.y0-2780)<3 and abs(r.y1-3500)<3:
            pix=pymupdf.Pixmap(doc,info["xref"])
            if pix.alpha or pix.n>3: pix=pymupdf.Pixmap(pymupdf.csRGB,pix)
            pix.save(f"{sys.argv[2]}/p{n+1}.png"); print(n+1,info["xref"],pix.width,pix.height,r)
