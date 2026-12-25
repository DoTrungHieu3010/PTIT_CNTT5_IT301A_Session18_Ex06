# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Không nhập thêm | Danh sách đã xếp dạng stt. mã tên, hạng, điểm, giờ (không sửa danh sách gốc) | Rỗng: Danh sách chờ đang trống |
| 2. Thêm hành khách chờ | Mã, tên, hạng thẻ, điểm, giờ (5 str) | Đã thêm MA (lưu chuẩn hoa thường, xóa khoảng trắng thừa) | Kiểm tra theo thứ tự: Mã hành khách phải có dạng VN và 4 chữ số; Hành khách đã trong danh sách chờ: MA; Tên hành khách không được để trống; Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường; Điểm tích lũy phải là số nguyên từ 0 đến 10000000; Giờ check-in phải có dạng HH:MM |
| 3. Cấp ghế Thương gia | Số ghế k (str chuyển int từ 1 đến n) | Được nâng hạng kèm danh sách k người và Còn m hành khách chờ (người còn lại giữ thứ tự đăng ký) | Danh sách rỗng: Danh sách chờ đang trống; k sai hoặc ngoài 1 đến n: Số ghế phải từ 1 đến n |
| 4. Thoát | Chọn 4 (str) | Tạm biệt! | Chọn ngoài 1 đến 4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo waitlist bằng make_waitlist().
2. Lặp vô hạn: in menu chính, đọc lựa chọn 1 đến 4.
3. Chọn 1: nếu rỗng in Danh sách chờ đang trống; ngược lại gọi priority_list(waitlist) và in bằng show_rows.
4. Chọn 2: nhập 5 thông tin, gọi add_passenger; thành công in Đã thêm MA, gặp ValueError in Lỗi kèm thông báo.
5. Chọn 3: nhập số ghế trống, gọi upgrade; thành công in Được nâng hạng, gọi show_rows và in số khách còn chờ; gặp ValueError in Lỗi kèm thông báo.
6. Chọn 4: in Tạm biệt! và thoát. Chọn khác 1 đến 4 thì báo lỗi và lặp tiếp.

## 3. Khóa tuple, chạy tay

Khóa của mỗi hành khách (mã, tên, hạng, điểm, giờ) là tuple 4 phần: (TIER_RANK[hạng], -điểm, giờ, mã).
Python so sánh hai tuple lần lượt từ trái sang phải:
1. TIER_RANK[hạng] nhỏ trước (Bạch kim 0, Vàng 1, Titan 2, Bạc 3, Thường 4).
2. Bằng hạng thì so -điểm tăng dần, tức điểm cao hơn có -điểm nhỏ hơn nên đứng trước.
3. Bằng điểm thì so giờ check-in HH:MM tăng dần (sớm trước).
4. Bằng giờ thì so mã hành khách tăng dần.

Chạy tay trên 7 hành khách mẫu:
VN1001 An: (3, -52000, 06:40, VN1001)
VN1002 Bình: (1, -88000, 06:55, VN1002)
VN1003 Chi: (0, -150000, 07:20, VN1003)
VN1004 Dũng: (1, -88000, 06:30, VN1004)
VN1005 Giang: (2, -61000, 06:10, VN1005)
VN1006 Hà: (4, 0, 06:05, VN1006)
VN1007 Khánh: (1, -120000, 07:05, VN1007)

Thứ tự kết quả sau khi xếp tăng dần theo khóa tuple:
1. VN1003 Chi (Bạch kim)
2. VN1007 Khánh (Vàng, 120000)
3. VN1004 Dũng (Vàng, 88000, 06:30)
4. VN1002 Bình (Vàng, 88000, 06:55)
5. VN1005 Giang (Titan)
6. VN1001 An (Bạc)
7. VN1006 Hà (Thường)

## 4. Hai cách làm sai và kết quả sai

Cách sai 1 (so tên hạng thẻ như chuỗi):
Kết quả ra: VN1001 (Bạc), VN1003 (Bạch kim), VN1006 (Thường), VN1005 (Titan), VN1007 (Vàng), VN1004 (Vàng), VN1002 (Vàng).
Lý do: so theo thứ tự bảng chữ cái và mã Unicode nên Bạc đứng trên Bạch kim, Thường đứng trên Vàng.

Cách sai 2 (dùng khóa (hạng, điểm, giờ) kèm reverse=True):
Kết quả ra: VN1006 (Thường), VN1001 (Bạc), VN1005 (Titan), VN1007 (Vàng, 120000), VN1002 (Vàng, 88000, 06:55), VN1004 (Vàng, 88000, 06:30), VN1003 (Bạch kim).
Lý do: reverse=True đảo ngược tất cả tiêu chí, làm Thường lên đầu và Bạch kim xuống cuối; ngay cả trong cùng hạng Vàng 88000 điểm, người check-in muộn (VN1002 lúc 06:55) cũng bị đảo lên trước người check-in sớm (VN1004 lúc 06:30).

## 5. Big-O

Gọi n là số hành khách trong danh sách chờ:
priority_list: thời gian O(n log n) vì dùng sorted() (Timsort của Python) với hàm khóa tính trong O(1) mỗi khách; bộ nhớ phụ O(n) cho list kết quả mới.
upgrade: thời gian O(n log n) vì gọi priority_list tốn O(n log n), tạo set mã người được cấp tốn O(k) và lọc người còn lại tốn O(n) (nhờ tra set O(1) trung bình); bộ nhớ phụ O(n).
Tra TIER_RANK tốn O(1) trung bình vì TIER_RANK là dict cài đặt bằng bảng băm (hash table), tính trực tiếp vị trí khóa từ mã băm thay vì duyệt tuần tự.
