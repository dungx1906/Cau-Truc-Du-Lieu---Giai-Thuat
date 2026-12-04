# Bài 5 — Phân tích lỗi mảng động

## 1. Kích thước và dung lượng (mã cũ)

| Lần append | _size | _capacity |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 3 |
| 3 | 3 | 3 |
| 4 | 4 | 5 |
| 5 | 5 | 5 |
| 6 | 6 | 7 |

__len__ trả _capacity thay vì _size, vì vậy trả 7 mặc dù chỉ có 6 phần tử.

## 2. Chỉ số

Mã cũ chấp nhận các chỉ số nguyên từ -6 đến -1 và từ 0 đến 6. Chỉ số 6 trỏ vào ô dự phòng (None). Chỉ số hợp lệ phải nằm từ -6 đến 5.

## 3. Mở rộng cộng 2

Sau n lần append (n >= 1), số lần resize là k = floor(n/2). Mỗi lần chép lần lượt 1, 3, 5, ..., 2k-1 tham chiếu.

Tổng = k² = floor(n/2)². Với n=10000, k=5000, tổng 25.000.000. Tổng thời gian Θ(n²); trung bình một lần append Θ(n).

## 4. Mở rộng gấp đôi

| Lần append gây resize | Dung lượng cũ → mới | Số chép |
|---:|---|---:|
| 2 | 1 → 2 | 1 |
| 3 | 2 → 4 | 2 |
| 5 | 4 → 8 | 4 |
| 9 | 8 → 16 | 8 |

10 điểm chép 1+2+4+8=15 tham chiếu. Với 10.000 điểm, dung lượng cuối 16384; tổng 1+2+4+...+8192 = 16384-1 = 16383.

Tổng chi phí chép nhỏ hơn 2n, nên append O(1) khấu hao, dù một lần resize có thể tốn O(n).

## 5. Bộ nhớ dự phòng

Khi mảng đầy c phần tử, lần append tiếp theo tăng dung lượng lên 2c, size thành c+1. Số ô trống là c-1 = size-2, nhỏ hơn size. Dung lượng luôn nhỏ hơn hai lần size khi mảng không rỗng. Riêng mảng rỗng có một ô dự phòng. Đánh đổi là cấp nhiều ô chưa dùng để giảm số lần cấp phát và sao chép.

## 6. Bộ dữ liệu thử

| Trường hợp | Mong đợi |
|---|---|
| Mảng rỗng | len=0, đọc a[0] hoặc a[-1] báo IndexError |
| Mảng 6 điểm, a[6] | IndexError: Chỉ số ngoài phạm vi phần tử |
| Mảng 6 điểm, a[-6] | GPS1 |
| Append 8 điểm | size=8, capacity=8, copies=7, a[-1]=GPS8 |

Sửa __len__ và _normalize_index dựa trên _size; append resize gấp đôi, không gọi append cho _data.
