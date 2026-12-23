import math
try:
    n=int(input())
except ValueError:
    print("Du lieu khong hop le")
else:
    if n<100 or n>999:
        print("Du lieu khong hop le")
    else:
        temp=n
        tong=0
        so_dao=0
        amstrong=0
        so_du=n%10
        tong+=so_du
        so_dao=so_dao*10+so_du
        amstrong+=so_du**3
        n//=10
        so_du=n%10
        tong+=so_du
        so_dao=so_dao*10+so_du
        amstrong+=so_du**3
        n//=10
        so_du=n%10
        tong+=so_du
        so_dao=so_dao*10+so_du
        amstrong+=so_du**3
        print(so_dao)
        print(tong)
        if so_dao==temp:
            print("True")
        else:
            print("False")
        if amstrong==temp:
            print("True")
        else:
            print("False")


