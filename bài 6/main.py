"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import (
    add_tx,
    balance,
    benchmark,
    make_book,
    money,
    running_balances,
    top_expenses,
    totals,
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Một dòng giao dịch: "GD001 | THU | 450.000đ"."""
    code, kind, amount = tx
    return f"{code} | {kind} | {money(amount)}"


def _parse_positive_int_str(raw_text):
    """Chuyển chuỗi nhập thành số nguyên dương (> 0), sai trả về None."""
    cleaned = raw_text.strip()
    if not cleaned:
        return None
    try:
        value = int(cleaned)
    except ValueError:
        return None
    if value > 0:
        return value
    return None


def view_menu(book):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm số dư sau mỗi giao dịch; 2 k giao dịch gần nhất (mới nhất trước)."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        balances = running_balances(book)
        for tx, bal in zip(book, balances):
            print(f"{format_tx(tx)} | số dư {money(bal)}")
    elif choice == "2":
        raw_k = input("Số giao dịch: ").strip()
        k_val = _parse_positive_int_str(raw_k)
        if k_val is None:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        start = max(0, len(book) - k_val)
        for tx in reversed(book[start:]):
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Chức năng 2: hỏi loại và số tiền; in mã mới và số dư hoặc "Lỗi: <thông báo>"."""
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ").strip()
    try:
        new_tx = add_tx(book, kind_text, amount_text)
        current_bal = balance(book)
        print(f"Đã ghi {new_tx[0]}. Số dư: {money(current_bal)}")
    except ValueError as err:
        print(f"Lỗi: {err}")


def report_menu(book):
    """Chức năng 3, menu phụ: 1 tổng thu, tổng chi, số dư; 2 top 3 khoản chi lớn nhất."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()

    if choice == "1":
        total_thu, total_chi, current_bal = totals(book)
        print(
            f"Tổng thu: {money(total_thu)} | "
            f"Tổng chi: {money(total_chi)} | "
            f"Số dư: {money(current_bal)}"
        )
    elif choice == "2":
        expenses = top_expenses(book, 3)
        if not expenses:
            print("Chưa có khoản chi nào.")
            return
        for idx, tx in enumerate(expenses, start=1):
            print(f"{idx}. {format_tx(tx)}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000."""
    rows = benchmark(SIZES, number=1)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    prev_ms = None
    for n, ms, byte_size in rows:
        ratio_text = ""
        if prev_ms is not None and prev_ms > 0:
            ratio_text = f" (x{ms / prev_ms:.1f})"
        print(f"{n} | {ms:.2f}{ratio_text} | {byte_size}")
        prev_ms = ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    book = make_book()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break

        try:
            if choice == "1":
                view_menu(book)
            elif choice == "2":
                add_menu(book)
            elif choice == "3":
                report_menu(book)
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except Exception as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
