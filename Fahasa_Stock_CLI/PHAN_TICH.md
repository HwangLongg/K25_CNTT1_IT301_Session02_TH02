# Phân tích kho sách Fahasa

## 1. Input / Output

| Chức năng | Input | Output | Lỗi |
|---|---|---|---|
| Xem kho | Danh sách sách | Các dòng sách, tổng số đầu sách, số cuốn và giá trị | Kho sách đang trống. |
| Nhập sách | Mã, số lượng; nếu mới thì thêm tên và giá (chuỗi) | Tồn mới hoặc số đầu sách mới | Mã sách không được để trống; Mã sách <MÃ> đã có trong kho (khi gọi add_book); Tên sách không được để trống; Giá bán phải là số nguyên dương; Số lượng phải là số nguyên dương |
| Bán sách | Mã, số lượng (chuỗi) | Số cuốn còn lại, có thể bằng 0 | Mã sách <MÃ> không có trong kho; Không đủ sách: còn <n> cuốn; Số lượng phải là số nguyên dương |
| Top 3 | Danh sách sách | Tối đa 3 sách tồn nhiều nhất | Kho sách đang trống. |
| Thoát | 5 | Đã đóng sổ kho. Hẹn gặp lại! | Không |
| Menu | Chuỗi 1 đến 5 | Gọi chức năng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Số lượng và giá bằng 0, âm, số thực, chữ hoặc rỗng đều bị từ chối. Kho giữ nguyên khi dữ liệu sai. Mã được bỏ khoảng trắng và chuyển thành chữ hoa.

## 2. Luồng chương trình

1. Tạo bản sao kho mẫu.
2. In menu và nhập lựa chọn.
3. Gọi chức năng tương ứng. Kiểm tra dữ liệu trước khi thay đổi kho. Nếu lỗi thì in thông báo.
4. Quay lại menu, nếu chọn 5 thì thoát.

## 3. Top 3

Không dùng sort trực tiếp vì sẽ đổi thứ tự kho. Dùng sorted để tạo danh sách mới, sắp xếp giảm dần theo tồn. Nếu bằng nhau thì giữ thứ tự ban đầu. Bộ nhớ phụ O(n).

## 4. Big-O

| Chức năng | Thời gian xấu nhất | Lý do |
|---|---|---|
| Xem kho | O(n) | Duyệt kho để in và tính tổng |
| Nhập sách | O(n) | Tìm mã trong kho |
| Bán sách | O(n) | Tìm mã rồi trừ tồn |
| Top 3 | O(n log n) | Sắp xếp bản sao rồi lấy 3 phần tử |
