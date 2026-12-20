import hoc_tap.tinh_diem
import hoc_tap.xep_loai


a = float(input())
b = float(input())
c = float(input())

dtb = hoc_tap.tinh_diem.tinh_trung_binh(a, b, c)
loai = hoc_tap.xep_loai.xep_loai(dtb)

print(f"{dtb:.2f}")
print(loai)