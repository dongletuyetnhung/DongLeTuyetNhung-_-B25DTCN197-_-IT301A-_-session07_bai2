# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ ghế | Không nhập thêm | In lưới ghế các hàng từ render(hall) kèm dòng Còn trống <a>/<n> ghế | Các hàng dùng chung tham chiếu: sửa một hàng không làm đổi các hàng khác |
| 2. Đặt ghế | Tên ghế (str, ví dụ "a5", "C5") | Đã đặt ghế <GHẾ>. | Sai dạng ghế ("5B", "CC5", ""): Lỗi: Ghế không hợp lệ; ngoài phòng ("F1", "A11", "A0"): Lỗi: Ghế ngoài phòng chiếu; ghế đã đặt: Lỗi: Ghế <GHẾ> đã có người đặt |
| 3. Hủy ghế | Tên ghế (str, ví dụ "c6", "C6") | Đã hủy ghế <GHẾ>. | Sai dạng ghế: Lỗi: Ghế không hợp lệ; ngoài phòng: Lỗi: Ghế ngoài phòng chiếu; ghế đang trống: Lỗi: Ghế <GHẾ> chưa được đặt |
| 4. Tìm ghế ngồi cùng nhau | Số người k (int từ 1 đến 10) | Gợi ý: <ghế đầu> đến <ghế cuối> hoặc Không còn đủ ghế liền nhau | Số người ngoài 1–10 hoặc không phải số nguyên: Lỗi: Số người phải là số nguyên từ 1 đến 10 |
| 5. Thoát & Menu chính | Lựa chọn menu (str 1–5) | Chọn 5: Chúc quý khách xem phim vui vẻ! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
1. Khởi tạo phòng chiếu mẫu hall = make_sample_hall() (5 hàng x 10 ghế, đã đặt sẵn A3, A4, C5, C6, C7, E1).
2. Vòng lặp vô hạn gọi show_menu() và đọc lựa chọn choice = input("Chọn chức năng (1-5): ").strip().
3. Nếu choice không thuộc {"1", "2", "3", "4", "5"}, in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và quay lại đầu vòng lặp.
4. Xử lý từng chức năng:
   - Chọn 1: in render(hall), gọi free_count(hall) lấy (free, total) và in Còn trống {free}/{total} ghế.
   - Chọn 2: đọc tên ghế từ input("Ghế (ví dụ C5): "), gọi seat = book(hall, raw_seat) và in Đã đặt ghế {seat}.; nếu gặp ValueError thì in Lỗi: {error}.
   - Chọn 3: đọc tên ghế từ input("Ghế (ví dụ C5): "), gọi seat = cancel(hall, raw_seat) và in Đã hủy ghế {seat}.; nếu gặp ValueError thì in Lỗi: {error}.
   - Chọn 4: đọc input("Số người: "), kiểm tra là số nguyên trong đoạn 1..10 (sai thì in Lỗi: Số người phải là số nguyên từ 1 đến 10); gọi block = find_block(hall, k), nếu có thì in Gợi ý: {block[0]} đến {block[1]}, ngược lại in Không còn đủ ghế liền nhau.
   - Chọn 5: in Chúc quý khách xem phim vui vẻ! và thoát vòng lặp.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

Sơ đồ tham chiếu của [["."] * 3] * 2 (nhân list chứa list con):
hall_loi ---> [ ref_row , ref_row ]
                  |         |
                  v         v
                [ "." , "." , "." ]   (cả 2 phần tử trỏ chung một list duy nhất)

Sơ đồ tham chiếu của [["." for _ in range(3)] for _ in range(2)] (tạo list mới cho mỗi hàng):
hall_dung ---> [ ref_0 , ref_1 ]
                   |       |
                   v       v
         [ ".", ".", "." ]   [ ".", ".", "." ]   (hai vùng nhớ list độc lập)

Kiểm chứng bằng toán tử is:
- Với hall_loi = [["."] * 3] * 2: hall_loi[0] is hall_loi[1] trả về True. Khi gán hall_loi[0][1] = "X", cả hall_loi[0] và hall_loi[1] đều biến thành [".", "X", "."].
- Với hall_dung = make_hall(2, 3): hall_dung[0] is hall_dung[1] trả về False. Khi gán hall_dung[0][1] = "X", chỉ hàng 0 đổi thành [".", "X", "."], còn hàng 1 giữ nguyên [".", ".", "."].

## 4. Công thức chỉ số và Big-O

Công thức đổi tên ghế chuẩn (ví dụ "C5") thành bộ chỉ số 0-based (row_idx, col_idx):
- row_idx = ord(row_char) - ord("A") (với "C": ord("C") - ord("A") = 67 - 65 = 2).
- col_idx = int(col_str) - 1 (với "5": 5 - 1 = 4).
Kết quả: "C5" -> (2, 4).

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (book) | O(1) | Tách chuỗi tên ghế ngắn cố định, tính trực tiếp chỉ số hàng/cột và truy cập/gán hall[row_idx][col_idx] trong thời gian hằng số |
| Đếm ghế trống (free_count) | O(R * C) | Phải duyệt qua tất cả R hàng, mỗi hàng đếm C ghế để tính tổng số ô "." |
| Tìm khối ghế (find_block) | O(R * C) | Duyệt tuần tự từ hàng đầu tới hàng cuối, trong mỗi hàng đi một lượt từ trái sang phải và tăng biến đếm chuỗi ghế trống liên tiếp streak (gặp "." tăng 1, gặp "X" đặt lại về 0, chạm k thì dừng ngay) |