# Viết chương trình theo đề bài.
muc_tieu=int(input())
tien_gui=int(input())
tong_tien_gui=0
dem_thang=0
while True:
  if tong_tien_gui>=muc_tieu:
    break
  else:
    tong_tien_gui+=tien_gui
    dem_thang+=1

print(dem_thang)
print(tong_tien_gui)