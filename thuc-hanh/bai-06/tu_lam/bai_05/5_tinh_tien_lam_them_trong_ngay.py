# Tự viết chương trình chính theo đề.
# Phần tính toán nằm trong hàm hoặc mô-đun được yêu cầu.
def tinh_luong (so_gio,don_gia,he_so_tang_ca=1.5):
  tien_thuong= 8*don_gia
  tang_ca= ((so_gio-8)*don_gia)*he_so_tang_ca
  tong_tien=tien_thuong+tang_ca
  return tien_thuong, tang_ca,tong_tien

sogio=float(input())
dongia=float(input())
thuong,tangca,tong=tinh_luong(sogio,dongia)
print (f"{thuong:.0f}")
print(f"{tangca:.0f}")
print(f"{tong:.0f}")