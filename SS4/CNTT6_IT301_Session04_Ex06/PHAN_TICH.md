# Phân tích lỗi: giao dịch lớn nhất tháng

## 1. largest([]) và cơ sở đúng

Danh sách rỗng có len bằng 0 nên không thỏa mãn điều kiện len(transactions) == 1 của mã cũ. Khi truy cập transactions[0], Python báo IndexError vì không có phần tử nào.

Cách sửa: nếu danh sách rỗng, trả None; nếu có đúng một phần tử, trả transactions[0].

## 2. Cây lời gọi

List tăng dần, mã cũ:

```text
largest([1, 2, 3])
├── largest([2, 3]) (để so sánh)
│   ├── largest([3])
│   └── largest([3])
└── largest([2, 3]) (để trả kết quả)
    ├── largest([3])
    └── largest([3])
```

List giảm dần, mã cũ:

```text
largest([3, 2, 1])
└── largest([2, 1])
    └── largest([1])
```

| List | Số lời gọi (kể cả lời gọi đầu tiên) |
|---|---:|
| [1, 2, 3] | 7 |
| [3, 2, 1] | 3 |

## 3. Số lời gọi đo được với list tăng dần

Tệp dem_loi_goi.py giữ nguyên thuật toán cũ và thêm biến toàn cục count. Biến được tăng một lần khi vào hàm và đặt lại về 0 trước mỗi lần đo.

| Độ dài | Số lời gọi đo được |
|---:|---:|
| 10 | 1.023 |
| 15 | 32.767 |
| 20 | 1.048.575 |

Với list tăng dần, mỗi tầng chưa đến cơ sở gọi đệ quy hai lần. T(n) = 2T(n-1) + 1, T(1) = 1. Suy ra T(n) = 2^n - 1, số lời gọi tăng theo O(2^n).

Với list giảm dần, phần tử đầu luôn lớn hơn giá trị lớn nhất của phần còn lại nên hàm trả kết quả ngay sau lần gọi đệ quy đầu. Chỉ cần n lời gọi.

## 4. Phần ghép mới; số lời gọi; Big-O

Lưu kết quả của phần còn lại trong biến rest_largest. So sánh phần tử đầu với biến này và trả lại số lớn hơn; không gọi lại hàm để tính cùng kết quả.

Với n >= 1, số lời gọi mới là n (gồm lời gọi ban đầu), hay n-1 lần gọi đệ quy. List rỗng chỉ cần một lời gọi.

Số lời gọi và phép so sánh là O(n). Tuy nhiên, nếu tính cả sao chép lát cắt Python, thời gian thực tế là O(n²). Độ sâu ngăn xếp đệ quy là O(n).

Ba câu hỏi kiểm tra:

1. List rỗng và list một phần tử đều trả về đúng giá trị.
2. Giá trị lớn nhất của toàn bộ list là số lớn hơn giữa phần tử đầu và giá trị lớn nhất của phần còn lại.
3. Mỗi lời gọi loại bỏ một phần tử nên tiến dần tới cơ sở.

## 5. Chi phí sao chép lát cắt

Với list dài m > 1, transactions[1:] tạo một list mới gồm m-1 phần tử. Với n phần tử ban đầu, tổng số tham chiếu phần tử được sao chép là:

`(n-1) + (n-2) + ... + 1 = n(n-1)/2`.

Vì vậy, thao tác sao chép mất O(n²) thời gian; trong lúc đi xuống, các list còn nằm trên ngăn xếp nên bộ nhớ phụ do lát cắt cũng có thể đạt O(n²). List 500 phần tử cần sao chép 124.750 tham chiếu. Với vài trăm phần tử, bản sửa vẫn đáp ứng kiểm thử, nhưng có thể tối ưu hơn bằng cách đệ quy theo chỉ số nếu ứng dụng cần dữ liệu lớn.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| [] | None | None |
| [75000] | 75000 | 75000 |
| [1, 2, 3] | 3 | 3 |
| [4, 9, 9, 1] | 9 | 9 |

Kết quả chạy `python kiem_tra.py`: 5/5 mục đạt, bao gồm 30 giao dịch tăng dần dưới 1 giây, 500 giao dịch giảm dần và bảo toàn list đầu vào.
