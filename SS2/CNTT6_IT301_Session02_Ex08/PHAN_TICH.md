# Phân tích lỗi: xem lịch sử đơn hàng theo trang

## 1. Công thức số trang

| Số đơn | n_orders // size | Số trang đúng |
|---|---|---|
| 6 | 2 | 2 |
| 7 | 2 | 3 |
| 0 | 0 | 0 |

Công thức làm tròn lên: `(n_orders + size - 1) // size` với size > 0. Phép chia nguyên 7 // 3 = 2 bỏ mất trang cuối còn một đơn.

## 2. start của trang 1 và công thức đúng

Trong mã cũ, trang 1 có start = 1 * 3 = 3, trong khi đơn mới nhất nằm ở chỉ số 0 của newest_first. Công thức đúng nếu dùng danh sách mới trước là `(page - 1) * size`.

## 3. Vì sao trang 0 hiện đơn; điều kiện cần kiểm tra

Trang 0 cho start = 0 nên lấy ba đơn mới nhất. Cần kiểm tra size > 0 và 1 <= page <= total_pages(len(orders), size). Nếu sai thì trả [].

## 4. Bộ nhớ phụ của orders[::-1]

Với 50.000 đơn, lát cắt tạo thêm danh sách 50.000 phần tử tham chiếu. Bộ nhớ phụ O(n).

## 5. Vị trí đơn mới nhất của trang page; chạy tay trang 2

Chỉ số bắt đầu trong orders: `i = len(orders) - 1 - (page - 1) * size`. Duyệt giảm i, dừng khi đủ size đơn hoặc i < 0. Trang 2: i = 7 - 1 - (2 - 1) * 3 = 3.

| Lượt | i | Đơn thêm vào kết quả |
|---|---|---|
| 1 | 3 | DH8004 |
| 2 | 2 | DH8003 |
| 3 | 1 | DH8002 |

Kết quả: ['DH8004', 'DH8003', 'DH8002'].

## 6. Bảng độ phức tạp

| | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước khi sửa | O(n) | O(n) |
| Sau khi sửa | O(size) | O(size) |

Gọi k là số đơn thực tế trên trang, k <= min(n, size). Chính xác hơn, bản sửa tốn O(k) thời gian và bộ nhớ tính cả list trả về; ngoài list này chỉ dùng O(1) bộ nhớ. Trang không hợp lệ trả về ngay.
