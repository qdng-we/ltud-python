# Viết chương trình theo đề bài.
try:
  m=int(input("Nhập số mục tiêu:"))
  n=int(input("Nhập số nguyên n:"))
  if n < 1:
    print("Lỗi so nguyên lớn hơn 0")
  else:
   so_dau=int(input())
   ket_qua=so_dau
   kc_min= abs(so_dau-m)
   for i in range(n-1):
     x=int(input())
     kc=abs(x-m)
     if kc_min > kc:
       kc_min=kc
       ket_qua=x
   print(ket_qua)
   print(kc_min)
except ValueError:
   print("Lỗi")