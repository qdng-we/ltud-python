# Kiểm tra hợp lệ, sau đó xét đều, vuông và cân.
try:
  a=float(input())
  b=float(input())
  c=float(input())
except ValueError:
  print("Cần nhập số")
else:
  if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Đều")
    elif (a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2) and a == b or b == c or a == c:
        print("Vuông cân")
    elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
        print("Vuông")
    elif a == b or b == c or a == c:
        print("Cân")
    else:
        print("Thường")
  else:
        print("Không hợp lệ")