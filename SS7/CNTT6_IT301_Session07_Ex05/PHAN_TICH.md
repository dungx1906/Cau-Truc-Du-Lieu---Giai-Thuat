# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem | Lựa chọn 1 | i. MÃ \| TRẠNG THÁI \| TIỀN; Tổng: n đơn | Rỗng: Chưa có đơn nào. |
| 2. Nhận | Mã PC + 4 chữ số, tiền nguyên dương | Đã nhận đơn PC1007. | Lỗi: Mã đơn phải có dạng PC và 4 chữ số; Lỗi: Số tiền phải là số nguyên dương |
| 3. Hủy | Mã đơn | Đã hủy k đơn. | Lỗi: Không có đơn PC1002 đang chờ; mã sai dạng |
| 4.1 Bỏ hủy | Menu phụ 1 | Đã bỏ k đơn hủy. Còn n đơn. | Rỗng: bỏ 0; giữ thứ tự MOI |
| 4.2 Gộp | Menu phụ 2 | Đã gộp k đơn trùng. Còn n đơn. | A, B, A không gộp; giữ đơn đầu nhóm; rỗng trả 0 |
| 4.3 Đảo | Menu phụ 3 | Đã đảo thứ tự danh sách. | Rỗng hoặc một đơn không thay đổi |
| 5. Thoát | Lựa chọn 5 | Đã chốt danh sách đơn. Tạm biệt! | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Menu phụ sai in Lựa chọn không hợp lệ. rồi quay về menu chính.
Chuẩn hóa mã bằng strip và upper; kiểm tra tiền trước khi thay đổi list.

## 2. Luồng chương trình

1. Khởi tạo bản sao 9 đơn mẫu.
2. In menu và đọc chức năng. Chọn nhận thì kiểm tra mã/tiền rồi append; chọn hủy thì duyệt tất cả đơn cùng mã còn MOI và đổi trạng thái HUY.
3. Dọn danh sách: đọc menu phụ; bỏ hủy bằng compact rồi cắt đuôi một lần; gộp bằng hai chỉ số đọc/ghi; đảo bằng left/right từ ngoài vào trong.
4. In kết quả, bắt ValueError để chương trình tiếp tục. Chọn 5 kết thúc.

## 3. Chạy tay compact

Quy ước A=PC1001, B=PC1002 (HUY), C=PC1003, D=PC1004 (HUY), E=PC1005, F=PC1006.
Chỉ số ghi là vị trí tiếp theo cho đơn MOI. Nếu đọc khác ghi, hoán đổi hai phần tử (2 lần gán vào list), rồi tăng ghi. Đơn HUY không làm tăng ghi.

| Chỉ số đọc | Chỉ số ghi (trước → sau) | Danh sách mã sau bước | Số lần gán tích lũy |
|---|---|---|---|
| 0 | 0 → 1 | A B C C D E E E F | 0 |
| 1 | 1 → 1 | A B C C D E E E F | 0 |
| 2 | 1 → 2 | A C B C D E E E F | 2 |
| 3 | 2 → 3 | A C C B D E E E F | 4 |
| 4 | 3 → 3 | A C C B D E E E F | 4 |
| 5 | 3 → 4 | A C C E D B E E F | 6 |
| 6 | 4 → 5 | A C C E E B D E F | 8 |
| 7 | 5 → 6 | A C C E E E D B F | 10 |
| 8 | 6 → 7 | A C C E E E F B D | 12 |

Kết quả compact: (7, 12). Danh sách vẫn dài 9; 7 đơn MOI giữ nguyên thứ tự ban đầu, hai đơn HUY ở đuôi.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần xóa có thể dịch O(n) phần tử; nếu xóa lần lượt ở đầu, tổng (n−1)+(n−2)+...+1 | O(n²) xấu nhất |
| Dồn tại chỗ | Quét n lần, tối đa 2n phép gán; cắt đuôi đúng một lần, không dịch phần còn lại | O(n) thời gian, O(1) bộ nhớ phụ của thuật toán |

Với 200.000 đơn xen kẽ MOI/HUY, cách remove liên tục có thể phải dịch hàng tỷ tham chiếu. Compact chỉ đọc 200.000 vị trí và hoán đổi khi cần. Lệnh `del orders[k:]` giải phóng n−k phần tử ở đuôi một lần; chi phí O(n−k), không phải dịch các phần tử giữ lại. Tổng vẫn O(n).

merge_duplicates: O(n), giữ phần tử đầu mỗi cụm bằng chỉ số ghi; không gộp các mã cách nhau. reverse_in_place: O(n), tối đa floor(n/2) lần hoán đổi, bộ nhớ phụ O(1). cancel_order: O(n), add_order: O(1) trung bình (append).
