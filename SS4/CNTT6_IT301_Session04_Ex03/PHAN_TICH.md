# Phân tích lỗi: trò chơi "Mã may mắn"

## 1. Chạy tay reverse_code("ABC")

| Lời gọi | Gọi tiếp | Giá trị trả về của mã cũ |
|---|---|---|
| reverse_code("ABC") | reverse_code("BC") | "ABC" |
| reverse_code("BC") | reverse_code("C") | "BC" |
| reverse_code("C") | reverse_code("") | "C" |
| reverse_code("") | Không gọi tiếp | "" |

Khi quay lên, mã cũ ghép "C" + "" = "C", rồi "B" + "C" = "BC", cuối cùng "A" + "BC" = "ABC". Kết quả không đổi vì ký tự đầu luôn được đặt ở đầu.

Cách sửa phần ghép: `return reverse_code(code[1:]) + code[0]`. Khi quay lên ta nhận lần lượt "", "C", "CB", "CBA".

## 2. Chạy tay is_symmetric("7887")

| Lời gọi | Chuỗi | Ghi chú |
|---|---|---|
| 1 | "7887" | 7 bằng 7, gọi tiếp với "88" |
| 2 | "88" | 8 bằng 8, gọi tiếp với "" |
| 3 | "" | Độ dài 0, điều kiện len(code) == 1 sai; truy cập code[0] gây IndexError |

## 3. Vì sao "121" vẫn đúng; mã độ dài lẻ thử thêm

"121" có hai đầu bằng nhau nên gọi tiếp với "2". Lúc này độ dài bằng 1, điều kiện cơ sở trả True. Với mã "12345", hai đầu 1 và 5 khác nhau, hàm trả False ngay. 

## 4. Cơ sở mới; kiểm tra với "", "11", "12"

Đổi điều kiện cơ sở thành `len(code) <= 1`. Chuỗi rỗng hoặc chỉ có một ký tự đều đối xứng.

| Đầu vào | Mong đợi | Sau sửa |
|---|---|---|
| "" | True | True |
| "11" | True | True |
| "12" | False | False |

## 5. Ba câu hỏi kiểm tra sau khi sửa

| Câu hỏi | reverse_code | is_symmetric |
|---|---|---|
| Cơ sở đúng chưa? | Chuỗi rỗng trả chuỗi rỗng. | Độ dài 0 hoặc 1 trả True. |
| Ghép kết quả đúng chưa? | Đảo phần còn lại rồi đặt ký tự đầu vào cuối. | Hai đầu khác nhau trả False; bằng nhau thì trả kết quả phần giữa. |
| Có tiến về cơ sở không? | Mỗi lần gọi giảm 1 ký tự. | Mỗi lần gọi giảm 2 ký tự. |

## 6. Số lời gọi với mã dài k ký tự; mã 5.000 ký tự

- reverse_code: k + 1 lời gọi tính cả lời gọi ban đầu và cơ sở; k lần gọi đệ quy.
- is_symmetric: tối đa floor(k/2) + 1 lời gọi tính cả ban đầu; floor(k/2) lần gọi đệ quy. Nếu gặp cặp ký tự không bằng nhau thì dừng sớm.
- Với độ dài 5.000, số lời gọi tương ứng là 5.001 và tối đa 2.501. Python thường giới hạn độ sâu đệ quy khoảng 1.000, nên các trường hợp cần đi sâu sẽ gây RecursionError. Đề bài thực tế chỉ quy định mã tối đa 20 ký tự nên không gặp giới hạn này.
- Do việc cắt và ghép chuỗi tạo chuỗi mới, thời gian của hai hàm trong trường hợp xấu nhất là O(k²), mặc dù số lời gọi là O(k).

## 7. Bộ dữ liệu thử

| Đầu vào | Loại | Mong đợi | Sau sửa |
|---|---|---|---|
| "12321" | Đối xứng lẻ | True | True |
| "7887" | Đối xứng chẵn | True | True |
| "1231" | Không đối xứng, hai đầu giống nhau | False | False |
| "" | Rỗng | True | True |

Kết quả chạy `python kiem_tra.py`: 4/4 mục đạt.
