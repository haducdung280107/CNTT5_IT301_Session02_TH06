# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Cách xem (`"1"` hoặc `"2"`); nếu chọn `"2"` thì nhập `k` (chuỗi chuyển sang `int > 0`) | - Cách `1`: Danh sách toàn bộ giao dịch kèm `số dư <tiền>` sau từng giao dịch (tính 1 lượt).<br>- Cách `2`: `Số giao dịch: <k>` và `<k>` giao dịch mới nhất (mới nhất đứng trước). | - Bẫy 2 (`k <= 0`, số thực, chữ): `Lỗi: Số giao dịch phải là số nguyên dương`<br>- Bẫy 5 (cách xem khác `1`, `2`): `Lựa chọn không hợp lệ.` |
| 2 | Loại (`str`, `"THU"`/`"CHI"`, không phân biệt hoa thường); số tiền (`int` dương) | `Đã ghi <mã>. Số dư: <tiền>` (ví dụ: `Đã ghi GD007. Số dư: 2.650.000đ`) | - Bẫy 1 (CHI > số dư hiện tại): `Lỗi: Không đủ tiền trong quỹ: số dư <tiền>` (giữ nguyên sổ; CHI đúng bằng số dư thì hợp lệ và số dư về `0đ`)<br>- Bẫy 2 (loại sai hoặc số tiền `0`, `-5`, `1.5`, chữ): thông báo lỗi tương ứng trong `add_tx` |
| 3 (2 báo cáo) | Loại báo cáo (`"1"` hoặc `"2"`) | - Báo cáo `1`: Tổng thu, tổng chi, số dư hiện tại.<br>- Báo cáo `2`: Top 3 khoản chi lớn nhất (bằng nhau giữ thứ tự trong sổ, không làm đổi sổ). | - Bẫy 4 (chưa có khoản chi): `Chưa có khoản chi nào.`<br>- Bẫy 5 (chọn khác `1`, `2`): `Lựa chọn không hợp lệ.` |
| 4 | Không cần nhập thêm (chạy `benchmark` với `n = 20000, 40000, 80000`) | Bảng gồm `n`, thời gian tính số dư cuối (`ms`), và `sys.getsizeof` của list sổ (`byte`), kèm hệ số tăng khi `n` gấp đôi. | Không có bẫy nhập liệu; nếu gặp lỗi ngoại lệ khi chạy sẽ bắt gọn và không làm đứng/thoát đột ngột chương trình. |
| Menu chính, menu phụ | Menu chính: chuỗi `"1"`–`"5"`; Menu phụ: chuỗi `"1"`–`"2"` | In menu tương ứng và thực thi chức năng được chọn; chọn `"5"` in `Chốt ca với số dư <tiền>. Tạm biệt!` và thoát. | - Bẫy 5 menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>- Bẫy 5 menu phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo sổ quỹ ban đầu bằng `so_quy.make_book()` (6 giao dịch `GD001`–`GD006`, quỹ đầu ca `OPENING = 2_000_000`).
2. Vào vòng lặp chính của `main.py`:
   - In menu chính (5 lựa chọn) và đọc lựa chọn từ người dùng.
   - Nếu chọn `"1"` (Xem sổ quỹ):
     - In menu phụ cách xem (`1` hoặc `2`).
     - Nếu chọn `"1"`: gọi hàm lấy sổ kèm số dư một lượt (`get_ledger_with_balance`) và in từng dòng.
     - Nếu chọn `"2"`: đọc `k`, kiểm tra `k` là số nguyên dương (`> 0`), gọi `get_recent_tx` (mới nhất trước) và in kết quả; nếu `k` sai thì in `Lỗi: Số giao dịch phải là số nguyên dương`.
     - Nếu cách xem khác `"1"`/`"2"`: in `Lựa chọn không hợp lệ.`.
   - Nếu chọn `"2"` (Ghi giao dịch):
     - Đọc loại giao dịch và số tiền, gọi `add_tx(so_quy_list, loai, so_tien)`.
     - Nếu hợp lệ: thêm giao dịch mã tự sinh (`GD007`, ...) vào sổ và in `Đã ghi <mã>. Số dư: <tiền>`.
     - Nếu vi phạm Bẫy 1 hoặc Bẫy 2: không sửa sổ, in thông báo lỗi tương ứng.
   - Nếu chọn `"3"` (Báo cáo):
     - In menu phụ báo cáo (`1` hoặc `2`).
     - Nếu chọn `"1"`: tính tổng thu, tổng chi, số dư hiện tại (`calc_summary`) và in ra.
     - Nếu chọn `"2"`: lấy top 3 khoản chi lớn nhất (`get_top_expenses`), giữ thứ tự xuất hiện trong sổ khi bằng tiền, không làm đổi sổ; nếu rỗng thì in `Chưa có khoản chi nào.`.
     - Nếu lựa chọn khác `"1"`/`"2"`: in `Lựa chọn không hợp lệ.`.
   - Nếu chọn `"4"` (Đo hiệu năng):
     - Gọi `benchmark()` với `n = 20000, 40000, 80000` và in bảng kết quả.
   - Nếu chọn `"5"` (Thoát):
     - Tính số dư hiện tại và in `Chốt ca với số dư <tiền>. Tạm biệt!`, kết thúc vòng lặp.
   - Nếu nhập lựa chọn menu chính khác `"1"`–`"5"`:
     - In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại đầu vòng lặp.

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | $1 + 2 + \dots + n = \frac{n(n+1)}{2}$ phép cộng/trừ | $O(n^2)$ | $\frac{40000 \times 40001}{2} = 800.020.000$ phép cộng/trừ (~vài giây đến hàng chục giây tùy máy, gây đứng hình khi `n` lớn) |
| Một lượt duyệt | $n$ phép cộng/trừ (duyệt qua từng giao dịch 1 lần, cộng dồn từ `OPENING`) | $O(n)$ | $40.000$ phép cộng/trừ (~chỉ khoảng `1–3 ms`, nhanh hơn rất nhiều so với giới hạn `1 giây`) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: *(Điền phiên bản Python và cấu hình máy khi chạy `python kiem_tra.py` trên máy của bạn, ví dụ: Python 3.12.x, môi trường thực thi hiện tại)*

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | *(tự động ghi/in khi chạy `benchmark()`)* | *(tự động ghi/in khi chạy `benchmark()`)* |
| 40.000 | *(tự động ghi/in khi chạy `benchmark()`)* | *(tự động ghi/in khi chạy `benchmark()`)* |
| 80.000 | *(tự động ghi/in khi chạy `benchmark()`)* | *(tự động ghi/in khi chạy `benchmark()`)* |

Nhận xét:
- Khi `n` tăng gấp đôi (`20.000 -> 40.000 -> 80.000`), thời gian tính số dư cuối bằng một lượt duyệt tăng tuyến tính khoảng `~2x` (phù hợp độ phức tạp $O(n)$).
- `sys.getsizeof(so_quy)` cũng tăng xấp xỉ gấp đôi vì mảng con trỏ (`PyObject**`) lưu tham chiếu tới các phần tử của `list` mở rộng theo kích thước `n`.
- `sys.getsizeof(list sổ)` **không** tính dung lượng của các list con `[mã, loại, số_tiền]` hay các chuỗi/số nguyên bên trong; nó chỉ đo kích thước bản thân đối tượng `list` cấp ngoài (bộ khung + bảng con trỏ tham chiếu).
