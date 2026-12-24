# Viết chương trình theo đề bài.
a=int(input())
b=int(input())
n=2
while True:
  if n%a==0 and n%b==0:
    print(n)
    break
  else:
    n+=1
    continue