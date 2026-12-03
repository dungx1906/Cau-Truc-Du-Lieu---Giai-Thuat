# Bài thực hành đệ quy và pytest

## Phân tích

1. Base case: Khi trị tuyệt đối của n nhỏ hơn 10, số có đúng một chữ số, kể cả 0.
2. Bỏ chữ số cuối bằng phép chia nguyên n // 10 sau khi lấy trị tuyệt đối.
3. Recursive case: Trả về 1 + count_digits(n // 10). Mỗi lời gọi giảm một chữ số.
4. Hàm chắc chắn dừng vì khi n >= 10, n // 10 là số nguyên không âm nhỏ hơn n. Sau hữu hạn bước, n < 10.

## Mô phỏng n = 1234

```text
count_digits(1234) = 1 + count_digits(123)
count_digits(123)  = 1 + count_digits(12)
count_digits(12)   = 1 + count_digits(1)
count_digits(1)    = 1
```

Thứ tự trả về: count_digits(1) = 1, count_digits(12) = 2,
count_digits(123) = 3, count_digits(1234) = 4.

Độ phức tạp: O(d) thời gian và O(d) bộ nhớ ngăn xếp, với d là số chữ số.

## Chạy kiểm thử

Mở terminal tại thư mục digit_exercise:

```bash
python -m pip install pytest
python -m pytest -v
```

Có 10 test độc lập: 8 test bắt buộc và 2 test bổ sung cho biên ±10^18.
