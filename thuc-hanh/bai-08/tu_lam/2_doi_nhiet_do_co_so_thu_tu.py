# Viết chương trình theo đề bài.

try:
  n=int(input())
except ValueError:
  print("Loi")
else:
  if n<1 or n>20:
    print("Gia tri n khong thoa")
  else:
    gia_tri_F=map(lambda a: a*9/5+32,range(0,n*5,5))
    for index,do_f in enumerate(gia_tri_F, start=1):
        print(index,do_f)