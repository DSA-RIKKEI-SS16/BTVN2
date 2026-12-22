# PHÂN TÍCH VÀ THIẾT KẾ — HỆ THỐNG KIỂM TRA TÀI KHOẢN CẢNH BÁO VIETINBANK

## 1. Phân tích Input / Output & Các bẫy dữ liệu (Edge Cases)

### Quy ước chuẩn hóa & kiểm tra hợp lệ
- **Số tài khoản**: Loại bỏ toàn bộ dấu cách (` `) và dấu gạch ngang (`-`). Hợp lệ khi chỉ gồm các chữ số (`0-9`) và có độ dài từ `9` đến `14` chữ số. Nếu sai, ném `ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")`.
- **Số tiền**: Phải là số nguyên không âm, không chứa dấu thập phân hay chữ cái, và có giá trị `>= 10000`. Nếu sai, ném `ValueError("Số tiền phải là số nguyên từ 10000 trở lên")`.

### Bảng Input / Output từng chức năng

| Chức năng | Input (Thường) | Output (Thường) | Bẫy dữ liệu & Xử lý |
| :--- | :--- | :--- | :--- |
| **1. Kiểm tra giao dịch** | Tài khoản nhận (`str`), Số tiền (`int`/`str`) | - Nếu thuộc danh sách đen: `CHẶN: tài khoản <số> nằm trong danh sách cảnh báo`<br>- Nếu an toàn: `Cho phép chuyển <tiền>đ tới <số>` | - **Bẫy 1**: `1903 5566 7788` và `1903-5566-7788` đều chuẩn hóa về `190355667788`.<br>- **Bẫy 2**: Số TK < 9 hoặc > 14 ký tự, có chữ, rỗng -> `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số`. Số tiền < 10.000, âm, thập phân, chữ -> `Lỗi: Số tiền phải là số nguyên từ 10000 trở lên`. |
| **2. Thêm tài khoản cảnh báo** | Tài khoản cần thêm (`str`) | `Đã thêm tài khoản <số> vào danh sách cảnh báo` | - **Bẫy 2**: Sai định dạng -> `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số`.<br>- **Bẫy 3**: Thêm số đã tồn tại (dù viết cách/gạch khác kiểu) -> `Lỗi: Tài khoản đã có trong danh sách cảnh báo`. |
| **3. Kiểm tra một lô tài khoản** | Chuỗi các số TK cách nhau dấu phẩy `,` | `Bị chặn: <k>/<tổng>` và danh sách các số bị chặn đúng theo thứ tự nhập | - **Bẫy 1 & 2**: Chuẩn hóa từng phần tử; nếu rỗng hoặc có phần tử sai định dạng -> báo lỗi mà không làm dừng chương trình.<br>- **Bẫy 5**: Lô 100.000 số tra trên tập 200.000 số hoàn thành trong ~0.11s (đạt yêu cầu < 2s) nhờ tra cứu `set`. |
| **4. Đo tra cứu list và set** | Không cần nhập (dùng `n = 10000, 20000, 40000`, `q = 2000`) | Bảng so sánh thời gian (ms) giữa `list` và `set` | - **Bẫy 4**: Toàn bộ việc tạo danh sách `list`, tập `set` và 2.000 số cần tra được dựng **ngoài** khối `timeit.timeit()`, chỉ đo duy nhất các phép kiểm tra `in`. |
| **5. Thoát & Nhập sai menu** | Lựa chọn `5` hoặc ký tự ngoài `1-5` | `Tạm biệt!` (khi chọn `5`) hoặc `Lỗi: Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5` | Không dừng đột ngột khi nhập sai menu hoặc gặp `EOFError`/`KeyboardInterrupt`. |

### Luồng chương trình (Mã giả)
```text
KHỞI TẠO tap_canh_bao = tao_tap_tra_cuu(make_blacklist())

LẶP VÔ HẠN:
    In menu chính (1..5)
    Đọc lua_chon từ người dùng
    NẾU lua_chon == "1":
        Nhập so_tk, so_tien
        Gọi kiem_tra_giao_dich(tap_canh_bao, so_tk, so_tien) -> In kết quả (bắt ValueError -> in "Lỗi: ...")
    NẾU lua_chon == "2":
        Nhập so_tk
        Gọi them_tai_khoan(tap_canh_bao, so_tk) -> In xác nhận (bắt ValueError -> in "Lỗi: ...")
    NẾU lua_chon == "3":
        Nhập chuoi_lo
        Gọi kiem_tra_lo(tap_canh_bao, chuoi_lo) -> In số bị chặn/tổng và danh sách bị chặn
    NẾU lua_chon == "4":
        Gọi do_thoi_gian() -> In bảng n | list (ms) | set (ms)
    NẾU lua_chon == "5":
        In "Tạm biệt!" và THOÁT VÒNG LẶP
    NGƯỢC LẠI:
        In thông báo lựa chọn không hợp lệ
```

---

## 2. Phân tích độ phức tạp (Big-O)

Giả sử danh sách cảnh báo có $n$ tài khoản và hệ thống cần thực hiện $q$ lượt tra cứu:

- **Dùng `in` trên `list`**:
  - Mỗi lần tra cứu phải duyệt tuần tự từ đầu đến cuối danh sách cho đến khi thấy phần tử (hoặc duyệt hết $n$ phần tử nếu không thấy).
  - Độ phức tạp 1 lần tra: **$O(n)$**.
  - Tổng chi phí cho $q$ lần tra: **$O(q \cdot n)$**.

- **Dùng `in` trên `set`**:
  - `set` trong Python cài đặt dựa trên bảng băm (hash table), tính mã băm của chuỗi số tài khoản và nhảy thẳng tới ô nhớ tương ứng.
  - Độ phức tạp trung bình 1 lần tra: **$O(1)$**.
  - Chi phí dựng `set` ban đầu từ danh sách $n$ phần tử: $O(n)$ (chỉ làm 1 lần khi khởi động).
  - Tổng chi phí cho $q$ lần tra: **$O(q)$** (tổng cả dựng + tra là $O(n + q)$).

---

## 3. Bảng số đo thực tế (Chức năng 4) & Kết luận gửi Ban quản lý

### Kết quả đo thực tế (`q = 2.000` lượt tra cứu mỗi mức `n`)

| n (số tài khoản cảnh báo) | list (ms) | set (ms) | Tốc độ `set` nhanh hơn `list` |
| :---: | :---: | :---: | :---: |
| 10.000 | 328.8 | 0.66 | ~498 lần |
| 20.000 | 653.3 | 0.97 | ~673 lần |
| 40.000 | 1436.2 | 0.56 | ~2.564 lần |

### Nhận xét khi `n` tăng gấp đôi
- **Với `list`**: Khi $n$ tăng gấp đôi (`10.000 -> 20.000 -> 40.000`), thời gian tra cứu tăng gần đúng **2 lần** (`328.8 ms -> 653.3 ms -> 1436.2 ms`), hoàn toàn khớp với độ phức tạp tuyến tính $O(n)$.
- **Với `set`**: Khi $n$ tăng gấp đôi (và gấp 4), thời gian tra cứu gần như **không đổi** (dao động quanh `0.56 - 0.97 ms`), khớp với độ phức tạp hằng số $O(1)$.

### Kết luận gửi Ban quản lý
- Ở quy mô thực tế của VietinBank iPay (hàng trăm nghìn tài khoản cảnh báo và hàng triệu giao dịch mỗi ngày), việc giữ `list` sẽ gây nghẽn cổ chai nghiêm trọng vì thời gian xử lý phình to tuyến tính theo độ lớn danh sách.
- Chuyển đổi cấu trúc tra cứu sang `set` giúp giảm thời gian phản hồi xuống mức gần như tức thì (dưới 1 ms cho 2.000 lượt tra, và chỉ ~0.11 giây cho lô 100.000 giao dịch trên tập 200.000 tài khoản), đồng thời không làm chậm hệ thống khi danh sách cảnh báo tiếp tục mở rộng trong tương lai. **Đề xuất phê duyệt chuyển đổi sang `set`.**
