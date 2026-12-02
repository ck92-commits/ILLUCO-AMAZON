"""ILLUCO_Amazon_NEW_SKU_TEST.xlsx: one row to test whether error 8567 (standard_product_id) is tied to the SKU.
The 7 new products were refused on 11/20-12/1 under their original SKUs although GS1 shows brand ILLUCO for every UPC
since 11/25-26. This copies the Double-Sided heads row (IDM-3CD41H, UPC 810194860898) from ILLUCO_Amazon_NEW_PRODUCTS.xlsx
under a new SKU, unchanged otherwise. Owner previews it only: "Ready" = the old SKU records were the block (then build
the other 6 the same way); 8567 again = the UPC check itself (Seller Support case).
usage: build_new_sku_test.py <out .xlsx>"""
import sys
import openpyxl

sys.path.insert(0, 'scripts')
from xlsx_thin import thin_rows

SRC, OLD, NEW = 'ILLUCO_Amazon_NEW_PRODUCTS.xlsx', 'IDM-3CD41H', 'IDM-3CD41H-1'
wb = openpyxl.load_workbook(SRC)
t = wb['Template']
keep = None
for r in range(8, t.max_row + 1):
    if t[f'A{r}'].value == OLD:
        keep = r
assert keep, OLD
for c in range(1, t.max_column + 1):          # move the row up to row 8, clear the rest
    t.cell(8, c).value = t.cell(keep, c).value
for r in range(9, t.max_row + 1):
    for c in range(1, t.max_column + 1):
        t.cell(r, c).value = None
t['A8'] = NEW
thin_rows(wb)
wb.save(sys.argv[1])
print('row 8:', t['A8'].value, '| parent', t['E8'].value, '| UPC', t['K8'].value, '| size', t['BB8'].value)
