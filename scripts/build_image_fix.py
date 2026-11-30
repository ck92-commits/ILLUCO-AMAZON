"""ILLUCO_Amazon_IMAGE_FIX.xlsx: swaps the old secondary images still live on the Light Blue 2X 5-pack (IDM2C42LB,
B0FCMVZH31) for the approved set already live on its Light Blue 1X and 3X siblings (B0F84VWGG5, B0F857HKBG).
Live galleries checked on 11/30: B0FCMVZH31 still showed 6 pre-11/20 images whose claims sales ruled out
("100 autoclave cycles", "40% clearer", "prevents fogging", "stain-resistant", "1/4 lambda"). One Edit (Partial Update)
row, other-image slots 1-7 (U-AA) only; the main image (T) is left alone until the designer's new main arrives.
The URLs are the images' own Amazon copies, so the file does not depend on this repository.
usage: build_image_fix.py <template .xlsx> <out .xlsx>"""
import copy, sys, urllib.parse
import openpyxl

sys.path.insert(0, 'scripts')
from xlsx_thin import thin_rows

AMZ = 'https://m.media-amazon.com/images/I/'
# slot order as live on B0F84VWGG5 / B0F857HKBG (11/30)
LB_5PACK_SET = ['7188e3nM4+L',   # What's in the box, Light Blue 5-pack
                '71uHxGQeF+L',   # key benefits, Ultra High Definition first
                '8133fLzD2FL',   # 2X & 3X premium magnification guide
                '71F9VbTTrqL',   # line comparison chart
                '71Y4MX7GhiL',   # Light Blue handle callouts
                '71AjtDV1xqL',   # care & sterilization: 5-minute autoclave, 100+ cycles
                '71TuDHNl86L']   # made for daily clinical use
ROWS = [('IDM2C42LB', LB_5PACK_SET)]

TPL, OUT = sys.argv[1:3]
wb = openpyxl.load_workbook(TPL)
t = wb['Template']
blank = copy.copy(t.cell(900, 1)._style)
for r in range(8, t.max_row + 1):
    for c in range(1, t.max_column + 1):
        cell = t.cell(r, c)
        if cell.value is not None or cell.comment:
            cell.value = None; cell.comment = None
        cell._style = copy.copy(blank)
assert [t[f'{c}4'].value for c in ('T', 'U', 'AA')] == ['Main Image URL', 'Other Image URL', 'Other Image URL']
for i, (sku, ids) in enumerate(ROWS):
    r = 8 + i
    t[f'A{r}'], t[f'B{r}'], t[f'C{r}'] = sku, 'PROFESSIONAL_HEALTHCARE', 'Edit (Partial Update)'
    for col, img in zip(('U', 'V', 'W', 'X', 'Y', 'Z', 'AA'), ids):
        t[f'{col}{r}'] = AMZ + urllib.parse.quote(img) + '.jpg'
thin_rows(wb)
wb.save(OUT)
for sku, ids in ROWS:
    print(sku, '->', len(ids), 'images:', ', '.join(ids))
