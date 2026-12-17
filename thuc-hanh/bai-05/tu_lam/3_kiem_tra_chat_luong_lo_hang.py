# Tự viết các hàm, sau đó viết phần chương trình chính.
def phan_tich_lo_hang(tong_so,so_loi):
  so_dat=tong_so-so_loi
  phan_tram_loi= (so_loi/tong_so)*100
  if phan_tram_loi <=5:
    dat_yeu_cau= True
  else:
    dat_yeu_cau = False
  return so_dat, phan_tram_loi, dat_yeu_cau

tong_so = int(input())
so_loi = int(input())
so_dat, phan_tram_loi, dat_yeu_cau = phan_tich_lo_hang(tong_so, so_loi)

print(so_dat)
print(f"{phan_tram_loi:.2f}%");
if dat_yeu_cau is True:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")
  