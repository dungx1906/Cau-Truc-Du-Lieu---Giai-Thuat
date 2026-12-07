# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ | Lựa chọn 1 | Sơ đồ và Còn trống a/n ghế | Không có |
| 2. Đặt ghế | Tên ghế (str) | Đã đặt ghế A5. | Lỗi: Ghế không hợp lệ; Ghế ngoài phòng chiếu; Ghế A5 đã có người đặt |
| 3. Hủy ghế | Tên ghế (str) | Đã hủy ghế C6. | Lỗi: Ghế không hợp lệ; Ghế ngoài phòng chiếu; Ghế C6 chưa được đặt |
| 4. Tìm nhóm | k (số nguyên 1–10) | Gợi ý: A5 đến A7 hoặc Không còn đủ ghế liền nhau. | Lỗi: Số người phải là số nguyên từ 1 đến 10 |
| 5. Thoát | Lựa chọn 5 | Chúc quý khách xem phim vui vẻ! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Phòng mẫu có 44/50 ghế trống. Tên ghế được bỏ khoảng trắng và chuyển chữ hoa.
5B, CC5, C-1 và chuỗi rỗng là sai dạng; F1, A11, A0 là ngoài phòng.
Thử nhóm 10 người được B1–B10; khối cuối hàng vẫn được xét. Phòng đầy trả None.

## 2. Luồng chương trình

1. Khởi tạo phòng mẫu, mỗi hàng là một list độc lập.
2. Lặp: in menu, đọc lựa chọn, thực hiện nghiệp vụ tương ứng.
3. Khi đặt/hủy, kiểm tra dạng và biên trước khi đổi ô.
4. Khi tìm nhóm, quét từng hàng từ A, đếm số ô trống liên tục; gặp X thì đặt bộ đếm về 0. Đủ k thì trả ngay hai đầu khối; hết phòng trả None.
5. Bắt ValueError và in thông báo; tiếp tục menu. Chọn 5 thì kết thúc.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

```mermaid
flowchart LR
  A["hall[0]"] --> B["List: . . ."]
  C["hall[1]"] --> B
```

`[["."] * 3] * 2` nhân tham chiếu, không nhân bản list con. Sửa hall[0][0] làm cả hai hàng đổi.

```mermaid
flowchart LR
  A["hall[0]"] --> B["List riêng 1"]
  C["hall[1]"] --> D["List riêng 2"]
```

```python
bad = [["."] * 3] * 2
good = [["."] * 3 for _ in range(2)]
assert bad[0] is bad[1]
assert good[0] is not good[1]
good[0][0] = "X"
assert good[1][0] == "."
```

## 4. Công thức chỉ số và Big-O

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Tạo phòng | O(RC) | Tạo R list, mỗi list C ô |
| Đặt / hủy | O(1) | Đổi tên ghế và truy cập trực tiếp một ô (độ dài tên bị giới hạn) |
| Đếm trống | O(RC) | Xét mỗi ô một lần |
| Tìm khối k ghế | O(RC) | Mỗi hàng quét một lần, dừng khi đủ k; bộ nhớ phụ O(1) |
| Vẽ phòng | O(RC) | Duyệt toàn bộ các ghế |

Đổi C5: row = ord("C") - ord("A") = 2, col = int("5") - 1 = 4.
Kiểm tra 0 ≤ row < R và 0 ≤ col < C trước khi truy cập.
