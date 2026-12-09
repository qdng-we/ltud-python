nam = int(input())
# Kết hợp and, or và các phép chia lấy dư.
if nam < 1:
  print("Năm không hợp lệ")
elif nam%400==0 or nam%4==0 and nam%100!=0:
  print("Năm nhuận")
else:
  print("Năm không nhuận")