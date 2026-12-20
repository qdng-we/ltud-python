# Tự viết chương trình chính theo đề.
# Phần tính toán nằm trong hàm hoặc mô-đun được yêu cầu.
phan_tram_muc_tieu=lambda gio_da_hoc,muc_tieu: 100 if gio_da_hoc >= muc_tieu else (gio_da_hoc / muc_tieu) * 100

giodahoc=int(input())
muctieu=int(input())
print (f"{phan_tram_muc_tieu(giodahoc,muctieu):.2f}")