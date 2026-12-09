diem = float(input())
vang = int(input())
# Dữ liệu sai → mức A → mức B → còn lại.
if diem<0.0 or diem>10.0 or vang<0:
  print("Dữ liệu sai")
elif diem >= 9.0 and vang == 0:
  print("Học bỗng A")
elif diem>=8.0 and vang <= 1:
  print("Học bỗng B")
else:
  print("Chưa đạt")