# Phân tích và thiết kế: đơn giao trong ngày GHTK

Dữ liệu: mỗi đơn là list gồm mã đơn, người nhận, quận và tiền thu hộ (số nguyên đồng). Danh sách mẫu có 5 đơn.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem đơn | Danh sách orders (list), không nhập thêm | Các đơn đánh số; Tổng: 5 đơn, thu hộ 2.149.000đ | Danh sách đơn đang trống. |
| 2. Thêm | Mã, tên, quận, COD (chuỗi) | Đã thêm đơn GH1006. Hiện có 6 đơn. | Lỗi: Mã đơn không được để trống; Mã đơn GH1001 đã tồn tại; Người nhận không được để trống; Quận không được để trống; Tiền thu hộ phải là số nguyên không âm |
| 3. Tìm | Mã đơn (chuỗi) | Tìm thấy đơn và số lần so sánh; gh1003 tìm được GH1003 sau 3 lần | Không tìm thấy đơn GH9999 (đã so sánh 5 mã). |
| 4. Đếm | Tên quận (chuỗi) | Quận cầu giấy có 2 đơn. Không khớp quận thì 0 đơn. | Lỗi: Quận không được để trống |
| 5. Thoát | Lựa chọn 5 | Đã lưu ca làm việc. Tạm biệt! | — |
| Menu | Chuỗi lựa chọn | Gọi chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Mã được strip và upper; tên và quận được strip; tra cứu quận không phân biệt hoa thường. Dữ liệu thêm không hợp lệ (ví dụ 12.5, -5000, abc) báo ValueError trước khi append, nên danh sách không thay đổi.

## 2. Luồng chương trình

1. Khởi tạo bản sao danh sách mẫu bằng make_orders().
2. In menu, đọc lựa chọn dưới dạng chuỗi và bỏ khoảng trắng.
3. Nếu 1: duyệt in từng đơn, tính tổng COD. Nếu 2: nhập đủ 4 trường, kiểm tra mã trùng và dữ liệu, thêm cuối nếu hợp lệ. Nếu 3: chuẩn hóa mã, tìm tuyến tính và dừng ngay khi khớp. Nếu 4: đếm đơn khớp quận. Nếu 5: in lời chào và thoát.
4. Nếu lựa chọn sai hoặc dữ liệu sai: in thông báo tương ứng, quay về menu. Không sửa dữ liệu khi thêm thất bại.

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---:|---:|
| Mã ở đầu (GH1001) | 1 | 1 |
| Mã ở cuối (GH1005) | 5 | n |
| Mã không có (GH9999) | 5 | n |

Tốt nhất O(1) với mã đầu, xấu nhất O(n) với mã cuối hoặc không có. Danh sách rỗng: 0 lần; chỉ tăng bộ đếm khi thật sự so sánh một mã.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| Xem và tổng COD | O(n) | Duyệt in và cộng COD, hai lượt tuyến tính |
| Thêm đơn | O(n) | Duyệt tìm mã trùng; append trung bình O(1) |
| Tra cứu | O(n) | Tìm tuyến tính, tốt nhất O(1) |
| Đếm theo quận | O(n) | Kiểm tra tất cả đơn |

Bộ nhớ phụ mỗi chức năng O(1), không tính danh sách lưu dữ liệu và độ dài chuỗi. Danh sách lưu n đơn tốn O(n).

## 5. Kiểm thử

Chạy `python kiem_tra.py` trong thư mục bài; bao gồm tổng, tìm mã, chuẩn hóa, thêm hợp lệ/sai, đếm theo quận, dữ liệu 100.000 đơn và chạy CLI.
