SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]
def make_staff():
    return [s[:] for s in SAMPLE_STAFF]
def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"
def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)
def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    target = code.strip().upper()
    for member in staff:
        if member[0].strip().upper() == target:
            return member
    return None
def add_sales(staff, code, amount_text):
    clean_code = code.strip().upper()
    member = find_staff(staff, clean_code)
    if member is None:
        raise ValueError(f"Không có nhân viên {clean_code}")

    amount = parse_positive(str(amount_text), "Doanh số phải là số nguyên dương")
    member[2] += amount
    return member
def remove_staff(staff, code):
    target = code.strip().upper()
    for index, member in enumerate(staff):
        if member[0].strip().upper() == target:
            return staff.pop(index)
    raise ValueError(f"Không có nhân viên {target}")
def ranking(staff):
    # Timsort ổn định: các nhân viên bằng doanh số vẫn giữ nguyên thứ tự gốc trong staff.
    return sorted(staff, key=lambda member: member[2], reverse=True)
def best_and_worst(staff):
    if not staff:
        return None, None
    best = staff[0]
    worst = staff[0]
    for member in staff[1:]:
        if member[2] > best[2]:
            best = member
        if member[2] < worst[2]:
            worst = member
    return best, worst
def count_kpi(staff, threshold_text):
    threshold = parse_positive(str(threshold_text), "Ngưỡng KPI phải là số nguyên dương")
    return sum(1 for member in staff if member[2] >= threshold)
def average_sales(staff):
    if not staff:
        return None
    total = 0
    for member in staff:
        total += member[2]
    return total / len(staff)
