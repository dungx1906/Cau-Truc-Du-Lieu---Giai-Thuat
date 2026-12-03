"""Tính tiền điện bậc thang EVN Hà Nội (giá minh họa, chưa VAT)."""

TIERS = [(50, 1893), (50, 1956), (100, 2271), (100, 2860), (100, 3197), (None, 3302)]
SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tiền điện theo các bậc, dùng đệ quy."""
    if kwh <= 0 or not tiers:
        return 0
    limit, price = tiers[0]
    used = kwh if limit is None else min(kwh, limit)
    return used * price + bill(kwh - used, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """Danh sách bộ (bậc, kWh, tiền) của các bậc có sử dụng."""
    if kwh <= 0 or not tiers:
        return []
    limit, price = tiers[0]
    used = kwh if limit is None else min(kwh, limit)
    return [(level, used, used * price)] + breakdown(kwh - used, tiers[1:], level + 1)


def total_bill(customers, tiers):
    """Tổng tiền điện; chia đôi danh sách để giới hạn độ sâu."""
    if not customers:
        return 0
    if len(customers) == 1:
        return bill(usage(customers[0]), tiers)
    mid = len(customers) // 2
    return total_bill(customers[:mid], tiers) + total_bill(customers[mid:], tiers)


def top_user(customers):
    """Hộ dùng nhiều nhất, ưu tiên hộ đứng trước khi bằng nhau."""
    if not customers:
        return None
    if len(customers) == 1:
        return customers[0]
    mid = len(customers) // 2
    left = top_user(customers[:mid])
    right = top_user(customers[mid:])
    return left if usage(left) >= usage(right) else right


def update_reading(customers, code, reading_text):
    """Chỉ cập nhật sau khi mã và chỉ số đã được kiểm tra hợp lệ."""
    code = code.strip().upper()
    customer = next((c for c in customers if c[0] == code), None)
    if customer is None:
        raise ValueError(f"Không có khách hàng {code}")
    text = reading_text.strip()
    if not text.isdecimal():
        raise ValueError("Chỉ số phải là số nguyên không âm")
    reading = int(text)
    if reading < customer[2]:
        raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({customer[2]})")
    customer[3] = reading
    return customer
