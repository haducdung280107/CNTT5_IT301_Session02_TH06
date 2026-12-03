# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | `sub_choice`: `str` (`1`, `2`) | Chọn `1`: in theo thứ tự trong bảng. Chọn `2`: in xếp hạng doanh số giảm dần, bằng nhau giữ thứ tự bảng gốc (`NV02` trước `NV04`) | Bảng rỗng: in `Chưa có nhân viên nào.` ngay. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | `sub_choice`: `str` (`1`, `2`); `code`: `str`; `amount_text`: `str` (nếu chọn `1`) | Chọn `1`: `Đã cập nhật: <mã> | <tên> | <doanh số mới> triệu`. Chọn `2`: `Đã xóa <mã> - <tên>. Còn <n> nhân viên.` | Mã không có: `Lỗi: Không có nhân viên <MÃ>`. Doanh số không phải số nguyên dương (`0`, âm, chữ, số thực): `Lỗi: Doanh số phải là số nguyên dương`. Bảng giữ nguyên |
| 3 | Không cần nhập thêm | Hai dòng `Cao nhất: ...` và `Thấp nhất: ...`; bằng doanh số lấy người đứng trước | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | `sub_choice`: `str` (`1`, `2`); `threshold_text`: `str` (nếu chọn `1`) | Chọn `1`: `Đạt KPI <ngưỡng> triệu: <số>/<n> nhân viên.` (tính cả `>=` ngưỡng). Chọn `2`: `Doanh số trung bình: <x,y> triệu.` (dấu phẩy) | Bảng rỗng: `Chưa có nhân viên nào.` (không chia cho 0). Ngưỡng KPI sai: `Lỗi: Ngưỡng KPI phải là số nguyên dương`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | `choice`: `str` (`1..5`); `sub_choice`: `str` | Chọn `5`: `Đã chốt bảng doanh số. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `staff = make_staff()` gồm 5 nhân viên mẫu (`NV01` đến `NV05`).
2. Lặp vô hạn in `show_menu()` và đọc `choice`:
   - `1` -> `view_menu(staff)`: nếu `staff` rỗng in `Chưa có nhân viên nào.`; ngược lại hỏi `sub_choice` (`1` in `staff`, `2` in `ranking(staff)`).
   - `2` -> `update_menu(staff)`: hỏi `sub_choice` (`1` đọc mã và doanh số cộng thêm, gọi `add_sales`; `2` đọc mã, gọi `remove_staff`). Bắt `ValueError` để in `Lỗi: ...` và giữ nguyên `staff`.
   - `3` -> `best_worst_menu(staff)`: gọi `best_and_worst(staff)`; nếu `(None, None)` in `Chưa có nhân viên nào.`, ngược lại in dòng `Cao nhất` và `Thấp nhất`.
   - `4` -> `stats_menu(staff)`: nếu `staff` rỗng in `Chưa có nhân viên nào.`; ngược lại hỏi `sub_choice` (`1` đọc ngưỡng KPI và gọi `count_kpi`; `2` gọi `average_sales` và định dạng 1 chữ số thập phân dùng dấu phẩy).
   - `5` -> in `Đã chốt bảng doanh số. Tạm biệt!` rồi `break`.
   - Khác `1..5` -> in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Xếp hạng: sort() hay sorted()

| Tiêu chí | `staff.sort(...)` | `sorted(staff, ...)` |
|---|---|---|
| Thứ tự bảng gốc | Làm **thay đổi trực tiếp** thứ tự của `staff` (vi phạm yêu cầu giữ thứ tự chấm công) | Giữ nguyên `staff`, trả về list mới đã xếp |
| Bộ nhớ phụ | `O(n)` nội bộ của Timsort (tại chỗ trên list gốc) | `O(n)` cho list kết quả mới |
| Bằng doanh số | Đều ổn định (Timsort) | Đều ổn định (Timsort), giữ người đứng trước |

**Lựa chọn:** Chọn `sorted(staff, key=lambda member: member[2], reverse=True)` vì không làm thay đổi thứ tự danh sách chấm công gốc `staff`, vẫn giữ đúng thứ tự khi bằng doanh số nhờ tính ổn định của Timsort.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | `O(n)` | `O(1)` |
| Sắp xếp rồi lấy đầu, cuối | `O(n log n)` | `O(n)` |

**Nhận xét:** `best_and_worst` chỉ duyệt một lượt từ phần tử thứ 2 với hai biến `best`, `worst` (so sánh `>` và `<` chặt để bằng nhau giữ người đứng trước), không sắp xếp nên nhanh hơn hẳn ở quy mô 200.000 nhân viên (`O(n)` so với `O(n log n)`) và chỉ tốn `O(1)` bộ nhớ phụ.
