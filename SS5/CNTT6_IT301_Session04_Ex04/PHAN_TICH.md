# Bài 4 – Tính tiền điện EVN Hà Nội

## Input/Output

| Chức năng | Input | Output và xử lý biên |
|---|---|---|
| 1 | Cách xem 1 hoặc 2; mã hộ nếu xem chi tiết | Danh sách hoặc từng bậc; 0 kWh báo không dùng điện; mã sai báo lỗi; menu phụ sai báo lựa chọn không hợp lệ |
| 2 | Mã, chỉ số mới | Chuẩn hóa mã bằng strip và upper; kiểm tra tồn tại, số nguyên không âm, không nhỏ hơn chỉ số cũ; sai giữ nguyên dữ liệu |
| 3 | Danh sách hộ | Tổng tiền điện; rỗng trả 0 |
| 4 | Danh sách hộ | Hộ có kWh lớn nhất; hòa lấy hộ đứng trước; rỗng trả None |
| 5 | Lựa chọn 5 | In lời chào và thoát |

Menu chính nhận 1–5; lựa chọn sai in thông báo rồi quay lại. Mọi lỗi ValueError được bắt ở CLI. Nghiệp vụ không đọc hoặc in dữ liệu.

## Thuật toán đệ quy

- bill: nếu kWh = 0 hoặc hết bậc, trả 0. Tính lượng điện thuộc bậc đầu; cộng tiền bậc đầu với kết quả gọi lại trên lượng còn lại và các bậc sau. Bậc cuối không giới hạn nên tiêu thụ hết phần còn lại.
- breakdown: cơ sở tương tự nhưng trả list rỗng; ghép bộ (bậc, kWh, tiền) với danh sách chi tiết của phần còn lại.
- total_bill: list rỗng trả 0, một hộ trả tiền của hộ đó. Chia đôi danh sách rồi cộng tổng hai nửa. Hai nửa nhỏ hơn danh sách hiện tại nên chắc chắn dừng.
- top_user: list rỗng trả None, một hộ trả hộ đó. Chia đôi, tìm hộ đứng đầu của hai nửa; so sánh kWh, nếu bằng chọn bên trái để giữ thứ tự ban đầu. Không gọi max().

## Chạy tay bill(230, TIERS)

| Tầng | kWh trước khi tính | kWh tính | Tiền | Còn lại |
|---|---:|---:|---:|---:|
| 1 | 230 | 50 | 94.650 | 180 |
| 2 | 180 | 50 | 97.800 | 130 |
| 3 | 130 | 100 | 227.100 | 30 |
| 4 | 30 | 30 | 85.800 | 0 |
| 5 | 0 | 0 | 0 | 0 |

Kết quả khi trả ngược: 85.800 → 312.900 → 410.700 → 505.350 đồng.

## Độ phức tạp

Gọi b là số bậc, n là số hộ. bill và breakdown có độ sâu O(b), không phụ thuộc vào số kWh; tối đa 7 tầng với bảng 6 bậc. Do cắt list và nối list, chi phí sao chép tổng theo bậc là O(b²), nhưng b cố định bằng 6.

Nếu dùng đệ quy tuần tự mỗi lần bỏ một hộ, total_bill có độ sâu O(n); với 2.000 hộ có nguy cơ RecursionError. Bài này chia đôi list, độ sâu O(log n), khoảng 12 tầng với 2.000 hộ cộng các tầng tính bill. Thời gian tính tiền O(n*b²) cộng O(n log n) do sao chép hai nửa; bộ nhớ phụ đỉnh O(n) do các list con và ngăn xếp O(log n). top_user tương tự. Không thay đổi dữ liệu đầu vào.

## Cách chạy

Trong thư mục bài, chạy python main.py. Chạy python kiem_tra.py để kiểm thử.
