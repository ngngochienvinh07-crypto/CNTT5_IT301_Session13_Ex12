# Phân tích và thiết kế: lượt dùng mã khuyến mãi

## 1. Input / Output

| Hàm / phương thức | Đầu vào | Trả về khi hợp lệ | Trong các bẫy |
|---|---|---|---|
| `add_code` | Mã chuỗi và số lượt nguyên | Thông báo thêm mã | Mã trùng hoặc số lượt không dương |
| `use` | Mã khách và mã khuyến mãi | Thông báo áp dụng, lượt còn | Mã thiếu, khách đã dùng hoặc mã hết lượt |
| `remaining` | Mã chuỗi | Số lượt còn | Mã không tồn tại trả âm một |

## 2. Chạy tay use của kịch bản

| Lệnh | Lượt còn lại XANH50 | Các cặp (khách, mã) đã dùng | Thông báo |
|---|---|---|---|
| Thêm XANH50, 2 lượt | 2 | Rỗng | Đã thêm |
| KH001 dùng XANH50 | 1 | KH001, XANH50 | Áp dụng thành công |
| KH001 dùng lại | 1 | Không đổi | Khách đã dùng mã |
| KH002 dùng XANH50 | 0 | Thêm KH002, XANH50 | Áp dụng thành công |
| KH003 dùng XANH50 | 0 | Không đổi | Mã hết lượt |
| KH003 dùng TET2026 | 0 | Không đổi | Mã không tồn tại |

## 3. Thiết kế dữ liệu, khóa tuple

Dict codes lưu mã và lượt còn lại. Set used lưu khóa tuple gồm khách và mã. Tuple giúp kiểm tra đúng một khách dùng đúng một mã; một khách vẫn được dùng mã khác.

## 4. Thứ tự kiểm tra

Kiểm tra mã có tồn tại, sau đó kiểm tra cặp khách và mã đã dùng, cuối cùng kiểm tra lượt còn. Thứ tự này giúp khách đã dùng nhận đúng thông báo kể cả mã vừa hết lượt.

## 5. Chi phí nếu dùng list

Tìm mã hoặc cặp đã dùng bằng list phải duyệt tuần tự, tốn O của số mã hoặc số lượt dùng mỗi lần. Nhiều thao tác lặp lại có thể thành O của n bình phương.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Mã mới, số lượt dương | Lưu mã và số lượt | Đạt |
| Mã đã thêm lần nữa | Báo mã trùng, không đổi lượt | Đạt |
| Một khách dùng cùng mã hai lần | Lần sau báo đã dùng, không trừ lượt | Đạt |
| Mã hết lượt hoặc không tồn tại | Báo đúng trạng thái | Đạt |
| 100000 lượt dùng | Hoàn thành trong giới hạn thời gian | Đạt |

## 7. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `add_code` | O của 1 trung bình | O của 1 mỗi mã mới |
| `use` | O của 1 trung bình | O của 1 mỗi lần thành công |
| `remaining` | O của 1 trung bình | O của 1 |
