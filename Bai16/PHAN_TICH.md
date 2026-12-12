# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` |List Lái xe |List mới sau khi xoay trái k bước |List rỗng trả [] |
| `rotate_v2(drivers, k)` |List Lái xe |List mới sau khi xoay trái k bước | List rỗng trả []|
| `next_round_message(drivers, k)` |List Lái xe |Chuỗi thông báo tài xế |List rỗng [] |

## 2. Giải pháp 1

Ý tưởng:

Dùng pop(0) và append()

Minh họa trên ví dụ ở mục 1:

["An", "Bình", "Chi", "Dũng", "Em"]

Lấy pop(0) tức "An" lần 1 "Bình" lần 2

append() tức "An" lần 1 "Bình" lần 2

["Chi", "Dũng", "Em", "An", "Bình"]

Mã giả:

Tạo danh sách mới từ drivers.
Nếu danh sách rỗng:
    Trả về danh sách mới.
Tính steps = k % số lượng tài xế.
Khởi tạo count = 0.
Trong khi count < steps:
    Lấy tài xế đầu tiên ra khỏi hàng.
    Đưa tài xế đó xuống cuối hàng.
    Tăng count lên 1.
Trả về danh sách mới.

## 3. Giải pháp 2

Ý tưởng:Dùng slicing

Minh họa trên ví dụ ở mục 1:

["An", "Bình", "Chi", "Dũng", "Em"]

drivers[2:] = ["Chi", "Dũng", "Em"]

drivers[:2] = ["An", "Bình"]

drivers[2:] + drivers[:2] = ["Chi", "Dũng", "Em", "An", "Bình"]

Mã giả:

Nếu drivers rỗng:
    Trả về [].
Tính offset = k % số lượng tài xế.
Lấy phần phía sau từ offset đến cuối.
Lấy phần phía trước từ đầu đến offset.
Ghép phần phía sau với phần phía trước.
Trả về danh sách mới.


## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| | | | | |

Phiên bản Python và máy đo:

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) |O(n²) |O(n)|
| Bộ nhớ phụ (Big-O) |O(n) |O(n) |
| Kết quả đo | | |
| Dễ đọc, dễ bảo trì |	Dễ hiểu  |dễ bảo trì nhưng cần hiểu slicing |
| Phù hợp với bối cảnh |Phù hợp dữ liệu nhỏ |Phù hợp dữ liệu lớn |

Giải pháp được chọn và lý do:

Chọn giải pháp 2 sử dụng slicing

Vì 

Không sửa danh sách gốc mà lại xử lý được dữ liệu lớn


## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
|1 |Bình, Chi, Dũng, Em, An |Chi, Dũng, Em |
|2 |Chi, Dũng, Em, An, Bình |An, Bình |
|3 |Kết thúc |Chi, Dũng, Em, An, Bình |

Số tham chiếu phải dịch: giải pháp 1 8, giải pháp 2 10
