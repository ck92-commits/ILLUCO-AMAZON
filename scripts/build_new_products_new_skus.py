"""ILLUCO_Amazon_NEW_PRODUCTS_NEW_SKUS.xlsx: ILLUCO_Amazon_NEW_PRODUCTS.xlsx with a new SKU (old SKU + "-1") on each
of the 7 new products, everything else unchanged (parents, UPCs, part numbers, FDA fields, images, prices).
Why: every upload under the original SKUs (11/20-12/1) was refused with 8567 although GS1 shows brand ILLUCO for all 7
UPCs since 11/25-26; the refused SKUs now sit in inventory as "Missing Information" records with no ASIN. New SKUs test
whether those records are the block. Owner previews first: 8567 on Product Id again = the UPC check (Seller Support).
usage: build_new_products_new_skus.py <out .xlsx>"""
import sys
import openpyxl

sys.path.insert(0, 'scripts')
from xlsx_thin import thin_rows

wb = openpyxl.load_workbook('ILLUCO_Amazon_NEW_PRODUCTS.xlsx')
t = wb['Template']
changed = []
for r in range(8, t.max_row + 1):
    sku = t[f'A{r}'].value
    if sku and t[f'D{r}'].value == 'Child':
        t[f'A{r}'] = sku + '-1'
        changed.append((sku, sku + '-1', t[f'K{r}'].value))
assert len(changed) == 7, changed
thin_rows(wb)
wb.save(sys.argv[1])
for old, new, upc in changed:
    print(f'{old:<12} -> {new:<14} UPC {upc}')
