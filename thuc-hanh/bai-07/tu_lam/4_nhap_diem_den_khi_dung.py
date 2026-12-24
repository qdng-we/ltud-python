dem=0
tong=0

while True:
  diem=float(input())
  if diem==-1:
    break
  if diem<0 or diem>10:
    continue
  dem+=1
  tong+=diem
    
if dem==0:
  print(dem)
  print("Khong co")
else:
  trungbinh=tong/dem
  print(dem)
  print(trungbinh)
    