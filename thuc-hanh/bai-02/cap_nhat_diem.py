diem = 100
#diem += 20
diem=diem+20
print(diem)
diem -= 15
print(diem)
diem *= 2
print(diem)
diem /= 3
print(diem)
diem //= 2
print(diem)
diem %= 5
print(diem)
#Phép chia / ở dòng trước đã biến diem thành số thực (float, giá trị 70.0)
#Khi thực hiện 70.0 //= 2, toán tử // làm tròn xuống phần nguyên nhưng 
# vẫn giữ nguyên kiểu float vì có số thực tham gia phép tính, nên kết quả hiển thị là 35.0.