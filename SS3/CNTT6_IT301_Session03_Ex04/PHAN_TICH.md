# Phân tích và thiết kế: bảng doanh số TGDĐ

Dữ liệu: mỗi nhân viên là list [mã, họ tên, doanh số tháng (triệu đồng)]. Bảng mẫu có 5 nhân viên, giữ thứ tự nhập.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng | Chuỗi lựa chọn 1 hoặc 2 | Theo thứ tự gốc hoặc giảm dần: NV03, NV01, NV02, NV04, NV05; đồng hạng giữ thứ tự gốc | Chưa có nhân viên nào.; Lựa chọn không hợp lệ. |
| 2. Cập nhật | Lựa chọn 1/2; mã chuỗi; số tiền chuỗi nếu cộng | Đã cập nhật: NV05 \| Đỗ Khoa \| 85 triệu; hoặc Đã xóa NV03 - Lê Phong. Còn 4 nhân viên. | Lỗi: Không có nhân viên NV09; Lỗi: Doanh số phải là số nguyên dương |
| 3. Cao/thấp | Không nhập thêm | Cao nhất: NV03 \| Lê Phong \| 150 triệu; Thấp nhất: NV05 \| Đỗ Khoa \| 60 triệu | Chưa có nhân viên nào.; nếu bằng nhau chọn người đứng trước |
| 4. Thống kê | Lựa chọn 1/2; ngưỡng KPI là chuỗi nếu đếm | Đạt KPI 100 triệu: 2/5 nhân viên.; Doanh số trung bình: 104,0 triệu. | Lỗi: Ngưỡng KPI phải là số nguyên dương; Chưa có nhân viên nào. |
| 5. Thoát | Lựa chọn 5 | Đã chốt bảng doanh số. Tạm biệt! | — |
| Menu chính, phụ | Chuỗi | Điều hướng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. (chính); Lựa chọn không hợp lệ. (phụ) |

Mã được chuẩn hóa bằng strip và upper. Số dương là số nguyên lớn hơn 0, không nhận 0, âm, số thực hay chữ; không thay đổi bảng nếu dữ liệu sai. KPI tính cả doanh số bằng ngưỡng.

## 2. Luồng chương trình

1. Tạo bản sao dữ liệu mẫu bằng make_staff().
2. Lặp menu chính. Chọn 1: nếu bảng rỗng in thông báo, nếu không chọn cách xem. Chọn 2: chọn cộng doanh số hoặc xóa; tìm mã, kiểm tra số trước khi cập nhật.
3. Chọn 3: duyệt một lượt tìm đồng thời cao nhất và thấp nhất. Chọn 4: nếu bảng không rỗng, chọn đếm KPI hoặc tính trung bình; nếu rỗng không chia cho 0.
4. Chọn 5: in lời chào và thoát. Lựa chọn sai hoặc ValueError: in thông báo rồi lặp lại.

## 3. Xếp hạng: sort() hay sorted()

| Cách | Thứ tự bảng gốc | Bộ nhớ phụ | Thời gian xấu nhất |
|---|---|---|---|
| list.sort() | Sắp xếp trực tiếp, thay đổi thứ tự | O(n) tối đa do vùng tạm của Timsort, không tạo list kết quả mới | O(n log n) |
| sorted() | Giữ nguyên thứ tự, tạo list mới | O(n) cho list mới và vùng tạm | O(n log n) |

Chọn sorted(staff, key=lambda row: row[2], reverse=True) vì bảng gốc dùng chấm công và không được đổi thứ tự. Python sắp xếp ổn định nên NV02 và NV04 có cùng doanh số 95 vẫn giữ thứ tự trước/sau. List kết quả là bản sao nông, đủ vì thao tác chỉ đọc.

## 4. Cao nhất và thấp nhất trong một lượt

Khởi tạo best và worst cùng trỏ nhân viên đầu. Duyệt từng người, cập nhật best khi doanh số lớn hơn và worst khi nhỏ hơn. Không cập nhật khi bằng nhau; không dùng max, min hoặc sắp xếp. Nếu bảng rỗng trả (None, None).

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối (giữ bảng gốc) | O(n log n) | O(n) |

Một lượt duyệt không cần xếp hạng toàn bảng nên nhanh hơn; sắp xếp rồi lấy cuối còn cần xử lý đúng việc chọn người đầu khi đồng hạng thấp nhất.

Tìm/cộng doanh số O(n), xóa O(n) vì tìm và dịch phần tử; đếm KPI và tính trung bình O(n). Các chức năng trên dùng O(1) bộ nhớ phụ ngoài bảng dữ liệu.

## 5. Kiểm thử

Chạy `python kiem_tra.py` trong thư mục bài. Bộ gốc kiểm tra cập nhật, xóa, xếp hạng, cao/thấp và đồng hạng, 200.000 nhân viên, thống kê, và CLI.
