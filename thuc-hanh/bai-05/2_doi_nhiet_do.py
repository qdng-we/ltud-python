def doi_c_sang_f(doC):
    return doC*9/5+32

do_C=float(input("Nhap do C:"))
do_F=doi_c_sang_f(do_C)

print (f"{do_F:.1f}")