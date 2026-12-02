"""ILLUCO_Amazon_NEW_PRODUCTS_FILL.xlsx: fills in the 7 new products after the owner creates them by hand from each
parent's Variations tab (12/2: the flat file kept failing with 8567 on the UPC, while the form accepts the UPCs).
The form only sets size/color, SKU, UPC, condition and price, so this sends everything else from
ILLUCO_Amazon_NEW_PRODUCTS.xlsx as Edit (Partial Update) rows on the same SKUs: titles, highlight, bullets, description,
keywords, images, FDA and compliance fields, dimensions, prices and the FBA channel. The UPC columns (J, K) are left
empty, so no new-product UPC check runs. The Grand parent row is dropped (it exists).
usage: build_new_products_fill.py <out .xlsx>"""
import sys
import openpyxl

sys.path.insert(0, 'scripts')
from xlsx_thin import thin_rows

wb = openpyxl.load_workbook('ILLUCO_Amazon_NEW_PRODUCTS.xlsx')
t = wb['Template']
assert (t['J4'].value, t['K4'].value) == ('Product Id Type', 'Product Id'), (t['J4'].value, t['K4'].value)
rows = [[t.cell(r, c).value for c in range(1, t.max_column + 1)]
        for r in range(8, t.max_row + 1) if t[f'A{r}'].value and t[f'D{r}'].value == 'Child']
assert len(rows) == 7, len(rows)
for r in range(8, t.max_row + 1):
    for c in range(1, t.max_column + 1):
        t.cell(r, c).value = None
for i, vals in enumerate(rows):
    r = 8 + i
    for c, v in enumerate(vals, 1):
        t.cell(r, c).value = v
    t[f'C{r}'] = 'Edit (Partial Update)'
    t[f'J{r}'] = None; t[f'K{r}'] = None
thin_rows(wb)
wb.save(sys.argv[1])
for i in range(7):
    r = 8 + i
    print(t[f'A{r}'].value, '|', t[f'C{r}'].value, '|', t[f'E{r}'].value, '|', t[f'BA{r}'].value, '|', t[f'BB{r}'].value)
