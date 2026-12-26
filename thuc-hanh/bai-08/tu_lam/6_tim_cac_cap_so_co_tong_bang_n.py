# Viết chương trình theo đề bài.
try:
  n=int(input())
  if n < 0 or n > 20:
    print("Loi")
  else:
   dem = 0
   for i in range(1,n+1):
     for j in range (1,n+1):
       if i<j and i+j==n:
         print(f"{i} {j}")
         dem += 1
   if dem == 0:
         print("Khong co")
except ValueError:
   print("Lỗi")