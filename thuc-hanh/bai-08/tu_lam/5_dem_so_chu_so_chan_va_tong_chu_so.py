# Viết chương trình theo đề bài.
def thong_ke_chu_so(n):
  if n==0:
    return 1,0
  dem=0
  tong=0
  while n>0:
    so_du=n%10
    if so_du % 2==0:
      dem+=1
    tong+=so_du
    n//=10
  return dem,tong
try:
  n=int(input())
  if n < 0:
    print("Loi")
except ValueError:
  print("Lỗi")
else:
  dem_chan,tong=thong_ke_chu_so(n)
  print(dem_chan)
  print(tong)