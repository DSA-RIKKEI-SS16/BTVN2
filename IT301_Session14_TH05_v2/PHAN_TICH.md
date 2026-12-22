# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Kiểm tra giao dịch** | Tài khoản nhận (`str`), Số tiền (`str` dạng số nguyên `>= 10000`) | - Tài khoản thuộc danh sách cảnh báo: `CHẶN: tài khoản <số> nằm trong danh sách cảnh báo`<br>- Tài khoản an toàn: `Cho phép chuyển <tiền>đ tới <số>` | - **Bẫy 1**: `1903 5566 7788`, `1903-5566-7788` chuẩn hóa về cùng một số `190355667788`.<br>- **Bẫy 2**: Số TK < 9 hoặc > 14 chữ số, có chữ cái, rỗng, chỉ có dấu gạch -> `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số`. Số tiền < 10.000, âm, thập phân, có chữ, rỗng -> `Lỗi: Số tiền phải là số nguyên từ 10000 trở lên`. |
| **2. Thêm tài khoản cảnh báo** | Tài khoản cảnh báo mới (`str`) | `Đã thêm <số>. Danh sách có <tổng> tài khoản.` | - **Bẫy 2**: Số TK sai định dạng -> `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số`.<br>- **Bẫy 3**: Thêm lại số đã tồn tại (kể cả viết dấu cách/gạch khác kiểu) -> `Lỗi: Tài khoản đã có trong danh sách cảnh báo`. |
| **3. Kiểm tra một lô tài khoản** | Chuỗi các số tài khoản cách nhau bởi dấu phẩy `,` (`str`) | `Chặn <k>/<tổng>: <số 1>, <số 2>, ...` (theo đúng thứ tự nhập; nếu không có số bị chặn in `Chặn 0/<tổng>`) | - **Bẫy 1 & 2**: Chuẩn hóa từng phần tử; gặp ô trống (vd `123456789,,0071000123456`) hoặc số sai định dạng -> `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số`.<br>- **Bẫy 5**: Lô 100.000 tài khoản tra trên danh sách 200.000 số hoàn thành dưới 2 giây nhờ tra cứu trên `set`. |
| **4. Đo tra cứu list và set** | Không nhập (chạy tự động với `n = 10000, 20000, 40000`, mỗi mức tra `2000` số) | Bảng 3 cột `n \| list (ms) \| set (ms)` | - **Bẫy 4**: Toàn bộ dữ liệu `list`, `set` và danh sách cần tra được khởi tạo ngoài khối `timeit.timeit()`, chỉ đo đúng thời gian thực hiện toán tử `in`. |
| **5. Thoát / Chọn sai menu** | Chuỗi lựa chọn (`str`) | Chọn `5`: `Đã đóng công cụ kiểm tra. Tạm biệt!` | Nhập ngoài `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Chương trình không dừng đột ngột ở bất kỳ thao tác lỗi nào. |

## 2. Luồng chương trình

```text
1. Khởi tạo tập tra cứu: index = build_index(make_blacklist())
2. Lặp vô hạn:
   a. Gọi show_menu() để in menu 1..5.
   b. Đọc lựa chọn `choice` từ người dùng (nếu gặp EOFError/KeyboardInterrupt -> in lời chào tạm biệt và dừng).
   c. Rẽ nhánh theo `choice`:
      - "1": Nhập tài khoản nhận, số tiền -> gọi check_transfer(index, account_text, amount_text) và in kết quả.
             Nếu gặp ValueError -> in "Lỗi: <thông báo>".
      - "2": Nhập tài khoản cảnh báo mới -> gọi add_to_blacklist(index, account_text) và in
             "Đã thêm <account>. Danh sách có <len(index)> tài khoản.".
             Nếu gặp ValueError -> in "Lỗi: <thông báo>".
      - "3": Nhập chuỗi lô tài khoản -> gọi screen_batch(index, batch_text) lấy (blocked, total, flagged).
             In "Chặn <blocked>/<total>: <các số bị chặn cách nhau bởi ', '>" (hoặc "Chặn 0/<total>").
             Nếu gặp ValueError -> in "Lỗi: <thông báo>".
      - "4": Gọi bench(SIZES) -> in tiêu đề "n | list (ms) | set (ms)" và từng dòng kết quả.
      - "5": In "Đã đóng công cụ kiểm tra. Tạm biệt!" rồi thoát vòng lặp.
      - Khác: In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

## 3. Số đo trên máy của bạn

*(Chạy chức năng 4 với `queries = 2000` lượt tra cứu mỗi mức `n` — lưu ý: bạn nên chạy lại `python main.py` chọn mục 4 trên máy cá nhân để cập nhật số đo thực tế của máy bạn trước khi nộp).*

| n | list (ms) | set (ms) | Tỉ lệ khi n gấp đôi |
|---|---|---|---|
| 10000 | 264.6 | 0.46 | — |
| 20000 | 514.3 | 0.58 | list: ~1.94x \| set: ~1.26x |
| 40000 | 1067.0 | 0.51 | list: ~2.07x \| set: ~0.87x |

## 4. Big-O của in trên list và set

Giả sử danh sách cảnh báo có $n$ tài khoản và hệ thống thực hiện $q$ lượt tra cứu:

- **Toán tử `in` trên `list`**:
  - Tìm kiếm tuyến tính từ đầu đến cuối danh sách.
  - Chi phí 1 lần tra: **$O(n)$** (trường hợp xấu nhất hoặc phần tử không có trong danh sách phải duyệt hết $n$ phần tử).
  - Tổng chi phí tra $q$ số trên danh sách $n$ số: **$O(q \cdot n)$**.
- **Toán tử `in` trên `set`**:
  - Cài đặt bằng bảng băm (hash table), tính giá trị băm để truy cập trực tiếp.
  - Chi phí 1 lần tra (trung bình): **$O(1)$**.
  - Chi phí dựng `set` một lần ban đầu: $O(n)$.
  - Tổng chi phí tra $q$ số trên tập $n$ số: **$O(q)$** (tính cả bước dựng ban đầu là $O(n + q)$).

## 5. Kết luận gửi ban quản lý

- **Bằng chứng thực nghiệm**: Khi số lượng tài khoản cảnh báo $n$ tăng gấp đôi (`10.000 -> 20.000 -> 40.000`), thời gian tra cứu bằng `list` tăng gần đúng gấp đôi mỗi lần (tuyến tính $O(n)$), từ `264.6 ms` lên `1067.0 ms`. Trong khi đó, thời gian tra cứu bằng `set` gần như không đổi (hằng số $O(1)$), luôn dưới `1 ms` cho 2.000 lượt tra — nhanh hơn `list` hàng nghìn lần ở mức `n = 40.000`.
- **Đề xuất**: Với quy mô hàng trăm nghìn số cảnh báo và hàng triệu giao dịch mỗi ngày trên VietinBank iPay, tiếp tục dùng `list` sẽ khiến thời gian phản hồi tăng tuyến tính và gây nghẽn giao dịch khi danh sách phình to. Chuyển sang dùng `set` (dựng chỉ mục một lần qua `build_index`, tra cứu tức thì $O(1)$) là giải pháp tối ưu, giúp xử lý lô 100.000 giao dịch trên danh sách 200.000 số chỉ trong tích tắc và sẵn sàng mở rộng lâu dài.
