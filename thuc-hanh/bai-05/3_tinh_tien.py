def tinh_tien(soluong,dongia=10000):
    return soluong*dongia

so_luong=int(input())
don_gia=int(input())
tienhang=tinh_tien(so_luong,don_gia)
print(f"Tien hang:{tienhang}")