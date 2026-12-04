"""ILLUCO_Amazon_NEW_PRODUCTS_GTIN_EXEMPT.xlsx: the new products file with Product Id Type "GTIN Exempt" and no UPC on
the 7 products, everything else unchanged. Why: Amazon refused the 7 GS1-valid UPCs with 8567 in every upload and in
the manual form (11/20-12/2), and Seller Support (case 23997555911, 12/3) only said to resubmit. Brand owner's way
around: list without a product ID under a GTIN exemption for brand ILLUCO. Upload only after Amazon approves the
exemption for this category, or the rows fail. Once these ASINs exist, never upload these UPCs as new products: that
would create duplicate ASINs.
usage: build_new_products_gtin_exempt.py <out .xlsx>"""
import sys
import openpyxl

sys.path.insert(0, 'scripts')
from xlsx_thin import thin_rows

wb = openpyxl.load_workbook('ILLUCO_Amazon_NEW_PRODUCTS.xlsx')
t = wb['Template']
assert (t['J4'].value, t['K4'].value) == ('Product Id Type', 'Product Id')
n = 0
for r in range(8, t.max_row + 1):
    if t[f'A{r}'].value and t[f'D{r}'].value == 'Child':
        t[f'J{r}'] = 'GTIN Exempt'
        t[f'K{r}'] = None
        n += 1
assert n == 7, n
thin_rows(wb)
wb.save(sys.argv[1])
for r in range(8, 16):
    print(t[f'A{r}'].value, '|', t[f'J{r}'].value, '|', t[f'K{r}'].value)
