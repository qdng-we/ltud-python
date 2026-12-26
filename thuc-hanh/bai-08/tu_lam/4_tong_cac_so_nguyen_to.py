# Viết chương trình theo đề bài.
import math
def la_so_nguyen_to(n):
  if n < 2:
    return False
  for i in range(2,math.isqrt(n)+1):
    if n % i==0:
      return False
  return True
try:
  n=int(input())
  if n < 0 or n >1000:
    print("n phải nằm trong khoảng 0 <= n <=1000")
except ValueError:
  print("Lỗi")
else:
  dem=0
  tong=0
  for i in range (2,n+1):
    if la_so_nguyen_to(i):
      dem+=1
      tong+=i
print(dem)
print(tong)
