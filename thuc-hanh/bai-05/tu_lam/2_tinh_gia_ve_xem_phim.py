# Tự viết các hàm, sau đó viết phần chương trình chính.
def tinh_gia_ve(tuoi,gia_goc=80000):
  if tuoi <12:
    return gia_goc*0.5
  elif tuoi >= 60:
    return gia_goc*0.7
  else:
    return gia_goc

tuoi = int(input())
if tuoi < 0:
  print("Tuổi không hợp lệ")
else:
  gia_ve1 = tinh_gia_ve(tuoi)
  gia_ve2 = tinh_gia_ve(gia_goc=100000,tuoi=tuoi)
  print(gia_ve1)
  print(gia_ve2)
  
        
