tong_doanh_thu = 0
tong_hoa_don = 0
hoa_don_lon = 0
khach_hang = 1

while True:
    gia_tri = int(input(f"Khách hàng {khach_hang} - Nhập giá trị hóa đơn: "))

    tong_doanh_thu += gia_tri
    tong_hoa_don += 1

    if gia_tri >= 1000000:
        hoa_don_lon += 1

    tiep_tuc = input("Có muốn nhập tiếp không? (C/K): ")

    if tiep_tuc == "K" or tiep_tuc == "k":
        break

    khach_hang += 1

if tong_hoa_don > 0:
    ty_le = (hoa_don_lon / tong_hoa_don) * 100
else:
    ty_le = 0

print("\n___ BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ___")
print(f"Tổng số hóa đơn đã xử lý: {tong_hoa_don} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {tong_doanh_thu:,} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {hoa_don_lon} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {ty_le:.1f}% trên tổng số đơn hàng.")