"""Chương trình CLI: VietinBank Account Watchlist."""

from danh_sach_den import (
    do_thoi_gian,
    kiem_tra_giao_dich,
    kiem_tra_lo,
    make_blacklist,
    tao_tap_tra_cuu,
    them_tai_khoan,
)


def in_menu():
    """Hiển thị menu chính của hệ thống."""
    print()
    print("===== VIETINBANK - CẢNH BÁO TÀI KHOẢN =====")
    print("1. Kiểm tra giao dịch")
    print("2. Thêm tài khoản cảnh báo")
    print("3. Kiểm tra một lô tài khoản")
    print("4. Đo tra cứu list và set")
    print("5. Thoát")


def xu_ly_kiem_tra_giao_dich(tap_canh_bao):
    """Chức năng 1: Kiểm tra một giao dịch chuyển tiền."""
    so_tk = input("Tài khoản nhận: ")
    so_tien = input("Số tiền: ")
    try:
        _, thong_bao = kiem_tra_giao_dich(tap_canh_bao, so_tk, so_tien)
        print(thong_bao)
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def xu_ly_them_tai_khoan(tap_canh_bao):
    """Chức năng 2: Thêm tài khoản vào danh sách cảnh báo."""
    so_tk = input("Tài khoản cần thêm: ")
    try:
        tk_moi = them_tai_khoan(tap_canh_bao, so_tk)
        print(f"Đã thêm tài khoản {tk_moi} vào danh sách cảnh báo")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def xu_ly_kiem_tra_lo(tap_canh_bao):
    """Chức năng 3: Kiểm tra một lô tài khoản cách nhau bởi dấu phẩy."""
    chuoi_lo = input("Nhập các tài khoản (cách nhau dấu phẩy): ")
    try:
        tong_so, bi_chan = kiem_tra_lo(tap_canh_bao, chuoi_lo)
        print(f"Bị chặn: {len(bi_chan)}/{tong_so}")
        if bi_chan:
            print("Các tài khoản bị chặn:", ", ".join(bi_chan))
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def xu_ly_do_thoi_gian():
    """Chức năng 4: Đo và in bảng so sánh thời gian tra cứu list và set."""
    ket_qua = do_thoi_gian()
    print("n | list (ms) | set (ms)")
    for n, list_ms, set_ms in ket_qua:
        print(f"{n} | {list_ms:.1f} | {set_ms:.2f}")


def main():
    """Vòng lặp chính của chương trình CLI."""
    tap_canh_bao = tao_tap_tra_cuu(make_blacklist())

    while True:
        in_menu()
        try:
            lua_chon = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("Tạm biệt!")
            break

        if lua_chon == "1":
            xu_ly_kiem_tra_giao_dich(tap_canh_bao)
        elif lua_chon == "2":
            xu_ly_them_tai_khoan(tap_canh_bao)
        elif lua_chon == "3":
            xu_ly_kiem_tra_lo(tap_canh_bao)
        elif lua_chon == "4":
            xu_ly_do_thoi_gian()
        elif lua_chon == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5")


if __name__ == "__main__":
    main()
