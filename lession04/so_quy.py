import sys
import timeit
OPENING = 2000000
def make_book():
    return [
        ["GD001", "THU", 450000],
        ["GD002", "CHI", 120000],
        ["GD003", "THU", 980000],
        ["GD004", "CHI", 300000],
        ["GD005", "THU", 215000],
        ["GD006", "CHI", 75000],
    ]
def make_big_book(n):
    book = []
    for i in range(1, n + 1):
        ma = f"GD{i:06d}"
        loai = "THU" if i % 2 == 1 else "CHI"
        so_tien = 10000 if loai == "THU" else 5000
        book.append([ma, loai, so_tien])
    return book
def dinh_dang_tien(so_tien):
    so_int = int(so_tien)
    la_am = so_int < 0
    chuoi_so = str(abs(so_int))
    nhom = []
    for i in range(len(chuoi_so), 0, -3):
        bat_dau = max(0, i - 3)
        nhom.append(chuoi_so[bat_dau:i])
    nhom.reverse()
    ket_qua = ".".join(nhom) + "đ"
    if la_am:
        return "-" + ket_qua
    return ket_qua
def tao_ma_tiep_theo(book):
    so_tiep = len(book) + 1
    return f"GD{so_tiep:03d}"
def tinh_so_du_tung_dong(book, so_du_dau=OPENING):
    so_du = so_du_dau
    ket_qua = []
    for gd in book:
        loai = gd[1]
        so_tien = gd[2]
        if loai == "THU":
            so_du += so_tien
        elif loai == "CHI":
            so_du -= so_tien
        ket_qua.append((gd, so_du))
    return ket_qua
def tinh_so_du_cuoi(book, so_du_dau=OPENING):
    so_du = so_du_dau
    for gd in book:
        if gd[1] == "THU":
            so_du += gd[2]
        elif gd[1] == "CHI":
            so_du -= gd[2]
    return so_du
def lay_k_giao_dich_gan_nhat(book, k):
    if k <= 0 or len(book) == 0:
        return []
    bat_dau = len(book) - 1
    ket_thuc = max(-1, len(book) - k - 1)
    ket_qua = []
    for i in range(bat_dau, ket_thuc, -1):
        ket_qua.append(book[i])
    return ket_qua
def add_tx(book, loai, so_tien, so_du_dau=OPENING):
    if not isinstance(loai, str):
        return False, "Loi: Loai giao dich phai la THU hoac CHI.", None
    loai_chuan = loai.strip().upper()
    if loai_chuan != "THU" and loai_chuan != "CHI":
        return False, "Loi: Loai giao dich phai la THU hoac CHI.", None
    if isinstance(so_tien, bool) or not isinstance(so_tien, int) or so_tien <= 0:
        return False, "Loi: So tien phai la so nguyen duong.", None
    so_du_hien_tai = tinh_so_du_cuoi(book, so_du_dau)
    if loai_chuan == "CHI" and so_tien > so_du_hien_tai:
        return False, f"Lỗi: Không đủ tiền trong quỹ: số dư {dinh_dang_tien(so_du_hien_tai)}", None
    ma_moi = tao_ma_tiep_theo(book)
    book.append([ma_moi, loai_chuan, so_tien])
    so_du_moi = so_du_hien_tai + so_tien if loai_chuan == "THU" else so_du_hien_tai - so_tien
    return True, f"Đã ghi {ma_moi}. Số dư: {dinh_dang_tien(so_du_moi)}", ma_moi
def tong_thu_chi_so_du(book, so_du_dau=OPENING):
    tong_thu = 0
    tong_chi = 0
    for gd in book:
        if gd[1] == "THU":
            tong_thu += gd[2]
        elif gd[1] == "CHI":
            tong_chi += gd[2]
    so_du = so_du_dau + tong_thu - tong_chi
    return tong_thu, tong_chi, so_du
def top_3_khoan_chi(book):
    ds_chi = []
    for gd in book:
        if gd[1] == "CHI":
            ds_chi.append(gd)
    if len(ds_chi) == 0:
        return []
    ds_chi_xep = sorted(ds_chi, key=lambda item: item[2], reverse=True)
    return ds_chi_xep[:3]
def benchmark():
    cac_moc = [20000, 40000, 80000]
    ket_qua = []
    ms_truoc = None
    byte_truoc = None
    for n in cac_moc:
        so_gia_lap = make_big_book(n)
        thoi_gian_sec = timeit.timeit(
            stmt=lambda: tinh_so_du_cuoi(so_gia_lap, OPENING),
            number=1,)
        ms_hien_tai = thoi_gian_sec * 1000.0
        byte_hien_tai = sys.getsizeof(so_gia_lap)
        ti_le_ms = None if ms_truoc is None or ms_truoc == 0 else ms_hien_tai / ms_truoc
        ti_le_byte = None if byte_truoc is None or byte_truoc == 0 else byte_hien_tai / byte_truoc
        ket_qua.append((n, ms_hien_tai, ti_le_ms, byte_hien_tai, ti_le_byte))
        ms_truoc = ms_hien_tai
        byte_truoc = byte_hien_tai
    return ket_qua