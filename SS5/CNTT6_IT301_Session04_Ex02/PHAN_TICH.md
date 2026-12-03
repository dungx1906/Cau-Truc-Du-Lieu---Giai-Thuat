# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1 | Tiền gửi nguyên từ 1 triệu đến 10 tỷ; lãi suất 0–20%, tối đa 2 chữ số thập phân | Lưu tiền gửi và lãi suất theo điểm cơ bản | ValueError từ parse_money hoặc parse_rate |
| 2 | Số tháng nguyên 1–600 | Số dư sau n tháng | Chưa nhập dữ liệu; số tháng ngoài miền |
| 3 | Mục tiêu nguyên từ 1 triệu đến 10 tỷ | Số tháng ít nhất, 0 nếu đã đạt | Mục tiêu sai; lãi bằng 0; quá 600 tháng |
| 4 | Số năm nguyên 1–50 | Danh sách số dư cuối từng năm | Chưa nhập dữ liệu; số năm ngoài miền |
| 5 | Lựa chọn 5 | Lời cảm ơn và kết thúc | Menu ngoài 1–5 in thông báo, nhập lại |

## 2. Luồng chương trình

- Khởi tạo tiền gửi và lãi suất bằng None.
- In menu, đọc lựa chọn. Nếu chọn 5 thì kết thúc.
- Nếu chọn 1, kiểm tra cả hai giá trị trước khi cập nhật.
- Với lựa chọn 2–4, kiểm tra dữ liệu đã được lưu, đọc tham số và gọi hàm nghiệp vụ phù hợp.
- Bắt ValueError, in Lỗi: kèm thông báo, quay lại menu.

## 3. Ba hàm đệ quy

Lãi mỗi tháng = số dư * rate_bp // 120000, làm tròn xuống.

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | months = 0 trả principal | Tính lãi, cộng vào số dư, gọi lại với months - 1 | months giảm sau mỗi bước |
| months_to_reach | principal >= target trả months; lãi = 0 hoặc months >= 600 thì báo lỗi | Cộng lãi và tăng months thêm 1 | Đạt mục tiêu hoặc chạm giới hạn 600 |
| yearly_table | years = 0 trả [] | Tính số dư sau 12 tháng, ghép với kết quả đệ quy years - 1 | years giảm đến 0 |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

months_to_reach gọi tối đa 601 tầng, tính cả lần gọi ban đầu ở tháng 0. Kiểm tra đạt mục tiêu trước kiểm tra giới hạn để chấp nhận đúng tháng 600. Giới hạn này thấp hơn giới hạn đệ quy mặc định thường là 1000 của Python, tránh RecursionError trong cách chạy CLI thông thường. Khi lãi bằng 0, số dư không đổi nên phải báo lỗi ngay thay vì tiếp tục gọi đệ quy.

balance_after có thời gian O(n), bộ nhớ ngăn xếp O(n). months_to_reach có thời gian và ngăn xếp O(k), với k tối đa 600. yearly_table tính 12 tháng mỗi năm; ghép list tạo chi phí tổng O(y²) do sao chép các danh sách, với y tối đa 50.

## 5. Kiểm thử

Chạy `python kiem_tra.py` trong thư mục bài. Tệp kiểm thử lấy nguyên bản từ GitHub.

