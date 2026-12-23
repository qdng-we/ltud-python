import hinh_hoc
a=float(input())
b=float(input())
c=float(input())

if hinh_hoc.la_hinh_thang_can(a,b,c):
    chuvi,dientich=hinh_hoc.tinh_hinh_thang_can(a,b,c)
    print(chuvi)
    print(dientich)
else:
    print("Khong la hinh thang can")
