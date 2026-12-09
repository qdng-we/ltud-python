tien_hang = int(input())
if tien_hang < 1:
  print("Giá trị đơn hàng không được <= 0")
elif tien_hang < 200000:
  print("15000")
  print(tien_hang+15000)
else:
  print("0")
  print(tien_hang)