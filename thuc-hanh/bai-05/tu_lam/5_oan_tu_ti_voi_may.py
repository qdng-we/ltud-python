# Tự viết các hàm, sau đó viết phần chương trình chính.
import random
def may_chon():
    return random.choice(["keo", "bua", "bao"])
def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif (
        (nguoi == "keo" and may == "bao")
        or (nguoi == "bua" and may == "keo")
        or (nguoi == "bao" and may == "bua")
    ):
        return "Thắng"
    else:
        return "Thua"
nguoi = input()
if not (nguoi == "keo" or nguoi == "bua" or nguoi == "bao"):
    print("Không hợp lệ")
else:
    may = may_chon()
    print(f"Máy chọn: {may}")
    ket_qua = xac_dinh_ket_qua(nguoi, may)
    print(ket_qua)