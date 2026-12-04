"""ILLUCO_Amazon_NEW_PRODUCTS_OFFER.xlsx: re-sends only the offer for the 7 new products. The 12/4 GTIN-exempt upload
succeeded (8/8) and created their ASINs (e.g. IDM-3CD41H = B0HTWWGW6Q, in its family), but Manage All Inventory shows
"Missing offer" on all 7: the price, condition and FBA channel did not attach to the new ASINs. Edit (Partial Update)
rows with item condition, list price, Your Price and the FBA channel, copied from ILLUCO_Amazon_NEW_PRODUCTS.xlsx.
usage: build_new_products_offer.py <template .xlsx> <out .xlsx>"""
import copy, sys
import openpyxl

sys.path.insert(0, 'scripts')
from xlsx_thin import thin_rows

OFFER = ['CD', 'CF', 'DD', 'DI']   # Item Condition, List Price, Fulfillment Channel Code (US), Your Price USD
src = openpyxl.load_workbook('ILLUCO_Amazon_NEW_PRODUCTS.xlsx')['Template']
rows = [(src[f'A{r}'].value, {c: src[f'{c}{r}'].value for c in OFFER})
        for r in range(8, src.max_row + 1) if src[f'A{r}'].value and src[f'D{r}'].value == 'Child']
assert len(rows) == 7
TPL, OUT = sys.argv[1:3]
wb = openpyxl.load_workbook(TPL)
t = wb['Template']
assert [t[f'{c}4'].value for c in OFFER] == ['Item Condition', 'List Price', 'Fulfillment Channel Code (US)',
                                            'Your Price USD (Sell on Amazon, US)'], [t[f'{c}4'].value for c in OFFER]
blank = copy.copy(t.cell(900, 1)._style)
for r in range(8, t.max_row + 1):
    for c in range(1, t.max_column + 1):
        cell = t.cell(r, c)
        if cell.value is not None or cell.comment:
            cell.value = None; cell.comment = None
        cell._style = copy.copy(blank)
for i, (sku, vals) in enumerate(rows):
    r = 8 + i
    t[f'A{r}'], t[f'B{r}'], t[f'C{r}'] = sku, 'PROFESSIONAL_HEALTHCARE', 'Edit (Partial Update)'
    for c, v in vals.items():
        t[f'{c}{r}'] = v
thin_rows(wb)
wb.save(OUT)
for sku, vals in rows:
    print(f'{sku:<12}', vals)
