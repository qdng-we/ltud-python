# Tự viết các hàm, sau đó viết phần chương trình chính.
def tinh_diem_trung_binh(diem1,diem2,diem3):
  return (diem1+diem2+diem3)/3

def du_dieu_kien(diem1,diem2,diem3):
  tb=tinh_diem_trung_binh(diem1,diem2,diem3)
  if(tb>=5 and (diem1>=3 and diem2>=3 and diem3>=3)):
    return True
  return False

diem1=float(input())
diem2=float(input())
diem3=float(input())
if du_dieu_kien(diem1,diem2,diem3)is False:
  print("Chưa đạt")
else:
  print("Đạt")