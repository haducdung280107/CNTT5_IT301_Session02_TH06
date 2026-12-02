from so_quy import (
    OPENING,
    add_tx,
    benchmark,
    dinh_dang_tien,
    lay_k_giao_dich_gan_nhat,
    make_book,
    tinh_so_du_cuoi,
    tinh_so_du_tung_dong,
    tong_thu_chi_so_du,
    top_3_khoan_chi,
)
def phan_tich_so_nguyen(chuoi_nhap):
    chuoi = chuoi_nhap.strip()
    if chuoi == "":
        return None
    hop_le = chuoi.isdigit() or (chuoi.startswith("-") and chuoi[1:].isdigit())
    if not hop_le:
        return None
    return int(chuoi)
def xu_ly_chuc_nang_1(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    chon = input("Chọn cách xem: ").strip()
    if chon == "1":
        ds_kem_so_du = tinh_so_du_tung_dong(book, OPENING)
        for gd, so_du in ds_kem_so_du:
            print(f"{gd[0]} | {gd[1]} | {dinh_dang_tien(gd[2])} | số dư {dinh_dang_tien(so_du)}")
    elif chon == "2":
        nhap_k = input("Số giao dịch: ").strip()
        k = phan_tich_so_nguyen(nhap_k)
        if k is None or k <= 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        ds_gan_nhat = lay_k_giao_dich_gan_nhat(book, k)
        for gd in ds_gan_nhat:
            print(f"{gd[0]} | {gd[1]} | {dinh_dang_tien(gd[2])}")
    else:
        print("Lựa chọn không hợp lệ.")
def xu_ly_chuc_nang_2(book):
    loai = input("Loại (THU/CHI): ").strip()
    nhap_tien = input("Số tiền (đồng): ").strip()
    so_tien = phan_tich_so_nguyen(nhap_tien)
    if so_tien is None:
        try:
            if "." in nhap_tien or "," in nhap_tien:
                so_tien = float(nhap_tien.replace(",", "."))
            else:
                so_tien = nhap_tien
        except ValueError:
            so_tien = nhap_tien
    _, thong_bao, _ = add_tx(book, loai, so_tien, OPENING)
    print(thong_bao)
def xu_ly_chuc_nang_3(book):
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    chon = input("Chọn báo cáo: ").strip()
    if chon == "1":
        tong_thu, tong_chi, so_du = tong_thu_chi_so_du(book, OPENING)
        print(f"Tổng thu: {dinh_dang_tien(tong_thu)}")
        print(f"Tổng chi: {dinh_dang_tien(tong_chi)}")
        print(f"Số dư: {dinh_dang_tien(so_du)}")
    elif chon == "2":
        top_chi = top_3_khoan_chi(book)
        if len(top_chi) == 0:
            print("Chưa có khoản chi nào.")
            return
        for i in range(len(top_chi)):
            gd = top_chi[i]
            print(f"{i + 1}. {gd[0]} | {gd[1]} | {dinh_dang_tien(gd[2])}")
    else:
        print("Lựa chọn không hợp lệ.")
def xu_ly_chuc_nang_4():
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    cac_dong = benchmark()
    for n, ms_tinh, ti_le_ms, kich_thuoc, ti_le_byte in cac_dong:
        if ti_le_ms is None:
            cot_ms = f"{ms_tinh:.2f}"
        else:
            cot_ms = f"{ms_tinh:.2f} (x{ti_le_ms:.1f})"
        if ti_le_byte is None:
            cot_byte = f"{kich_thuoc}"
        else:
            cot_byte = f"{kich_thuoc} (x{ti_le_byte:.1f})"
        print(f"{n} | {cot_ms} | {cot_byte}")
def main():
    book = make_book()
    while True:
        print("\n===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
        print("1. Xem sổ quỹ")
        print("2. Ghi giao dịch")
        print("3. Báo cáo")
        print("4. Đo hiệu năng")
        print("5. Thoát")

        lua_chon = input("Chọn chức năng (1-5): ").strip()
        if lua_chon == "1":
            xu_ly_chuc_nang_1(book)
        elif lua_chon == "2":
            xu_ly_chuc_nang_2(book)
        elif lua_chon == "3":
            xu_ly_chuc_nang_3(book)
        elif lua_chon == "4":
            xu_ly_chuc_nang_4()
        elif lua_chon == "5":
            so_du_cuoi = tinh_so_du_cuoi(book, OPENING)
            print(f"Chốt ca với số dư {dinh_dang_tien(so_du_cuoi)}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
if __name__ == "__main__":
    main()