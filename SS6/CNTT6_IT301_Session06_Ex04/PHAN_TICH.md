# Bài 4 — Phân tích lỗi lịch trực

## 1. Tham chiếu list

`[[]] * 3` tạo 3 ô trong list ngoài nhưng chỉ một list con.

| Ô | Đối tượng được tham chiếu |
|---|---|
| board[0] | list A |
| board[1] | list A |
| board[2] | list A |

Do đó `board[0] is board[1]` là True. Khi thêm An vào list A, cả ba ngày đều hiện An.

## 2. Sửa make_board

```python
return [[] for _ in range(days)]
```

Mỗi lượt tạo một list con mới. `make_board(3)[0]` và các ô còn lại của cùng lịch là các đối tượng riêng:

```python
board = make_board(3)
assert board[0] is not board[1]
assert board[0] is not board[2]
assert board[1] is not board[2]
```

## 3. Chạy tay remove_absent cũ

| Chỉ số | Tên đang xét | List sau lượt |
|---|---|---|
| 0 | An | An, Bình, Chi, Dũng, Em |
| 1 | Bình | An, Chi, Dũng, Em |
| 2 | Dũng | An, Chi, Dũng, Em |
| 3 | Em | An, Chi, Dũng, Em |

Chi dồn về ô 1 sau khi xóa Bình, nhưng vòng lặp chuyển sang ô 2 nên bỏ qua Chi.

## 4. Tên trùng

Với [An, An, Bình, An], vắng An: lượt 0 xóa An đầu, còn [An, Bình, An]; lượt 1 xét Bình; lượt 2 xét An nhưng remove xóa An đầu tiên còn lại. Kết quả [Bình, An], sai vì vẫn còn An.

## 5. Sửa xóa tại chỗ

Chuyển absent thành set rồi lọc những tên không vắng. Gán lát cắt drivers[:] thay toàn bộ nội dung mà giữ nguyên đối tượng.

```python
drivers = ["An", "Bình", "Chi"]
same = drivers
assert same is drivers
remove_absent(drivers, ["Bình", "Chi"])
assert same is drivers
assert same == ["An"]
```

Với n tài xế và m tên vắng: thời gian trung bình O(n + m), bộ nhớ phụ O(n + m). Tra cứu set trung bình O(1).

## 6. Dữ liệu thử

| drivers | absent | Kết quả |
|---|---|---|
| [An, Bình, Chi, Dũng, Em] | [Bình, Chi] | [An, Dũng, Em] |
| [An, An, Bình, An] | [An] | [Bình] |
| [An, Bình] | [] | [An, Bình] |
| [An, Bình] | [An, Bình] | [] |
