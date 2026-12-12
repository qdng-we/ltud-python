# Nhập ba chuỗi, kiểm tra dữ liệu rồi xét quyền truy cập.
thanh_vien=input()
tra_phi=input()
quan_tri_vien=input()
if (thanh_vien =='True' or thanh_vien == 'False') and (tra_phi == 'True' or tra_phi == 'False') and (quan_tri_vien == 'True' or quan_tri_vien == 'False'):
  if (thanh_vien == 'True' and tra_phi == 'True') or quan_tri_vien == 'True':
    print("Truy cập được phép")
  else:
    print("Không được phép truy cập")
else:
  print("Dữ liệu không hợp lệ")