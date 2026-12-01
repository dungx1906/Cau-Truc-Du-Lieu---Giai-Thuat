# Phân tích lỗi: tra cứu đơn hàng theo mã

## 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét

Với 4 đơn, điều kiện cũ là i < 3; i nhận 0, 1, 2. Đơn DH1004 ở vị trí 3 bị bỏ sót.

## 2. Bảng chạy tay lần tra DH0903

| Lượt | i | checked | Đơn đang xét | Ghi chú            |
|------|---|---------|--------------|--------------------|
| 1    | 1 | 1       | DH0901       | Không khớp, tăng i |

| 2    | 1 | 1       | DH0902       | Đã hủy, continue   |

| 3    | 1 | 1       | DH0902       | Lặp lại            |

Vì sao vòng lặp không dừng: Từ lượt 2, i luôn bằng 1 vì continue bỏ qua lệnh tăng i. Điều kiện i < 2 luôn đúng. i và checked trong bảng là giá trị sau mỗi lượt.

## 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp

Lệnh continue làm bỏ qua i += 1. Sửa bằng cách đếm trước, kiểm tra trạng thái và mã trong cùng điều kiện:

```python
while i < len(orders):
    checked += 1
    if orders[i]['status'] != 'Đã hủy' and orders[i]['code'] == code:
        return i, checked
    i += 1
```

Mỗi lượt chưa tìm thấy đều tăng i, lượt tìm thấy kết thúc hàm.

## 4. Đơn đã hủy có được cộng vào checked không

Không. Mã cũ dùng continue trước checked += 1; mã sửa phải đếm cả đơn đã hủy.

## 5. Tra mã DH0902 phải trả về gì

(None, 3), vì DH0902 bị hủy, không được trả về vị trí 1 và phải xét hết ba đơn.

## 6. Số đơn đã xét trong trường hợp tốt nhất và xấu nhất

Với n > 0, tốt nhất xét 1 đơn khi mã hợp lệ ở đầu (O(1)); xấu nhất xét n đơn khi mã hợp lệ đứng cuối hoặc không có mã hợp lệ (O(n)). Danh sách rỗng xét 0 đơn; bộ nhớ phụ O(1).

## 7. Ba bộ dữ liệu thử

| Bộ | Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| Mã có | today, DH1004 | (3, 4) | (3, 4) |
| Mã không có | today, DH9999 | (None, 4) | (None, 4) |
| Danh sách rỗng | [], DH1001 | (None, 0) | (None, 0) |

Thử thêm week với DH0903 → (2, 3) và DH0902 → (None, 3).
