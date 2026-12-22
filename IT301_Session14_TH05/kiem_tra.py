"""Bộ kiểm thử tự động 5 mục cho VietinBank Account Watchlist CLI."""

import subprocess
import sys
import time

from danh_sach_den import (
    chuan_hoa_tai_khoan,
    do_thoi_gian,
    kiem_tra_giao_dich,
    kiem_tra_lo,
    make_blacklist,
    tao_tap_tra_cuu,
    them_tai_khoan,
)


def muc_1_chuan_hoa_va_kiem_tra_giao_dich():
    tap = tao_tap_tra_cuu(make_blacklist())

    # Bẫy 1: viết nhiều kiểu
    assert chuan_hoa_tai_khoan("1903 5566 7788") == "190355667788"
    assert chuan_hoa_tai_khoan("1903-5566-7788") == "190355667788"

    ok, msg = kiem_tra_giao_dich(tap, "1903 5566 7788", "500000")
    assert not ok
    assert msg == "CHẶN: tài khoản 190355667788 nằm trong danh sách cảnh báo"

    ok, msg = kiem_tra_giao_dich(tap, "0071000123457", "2000000")
    assert ok
    assert msg == "Cho phép chuyển 2.000.000đ tới 0071000123457"

    # Bẫy 2: tài khoản và số tiền sai
    for tk_sai in ["", "12345678", "123456789012345", "1903abc5566"]:
        try:
            chuan_hoa_tai_khoan(tk_sai)
            assert False, f"Phải báo lỗi cho {tk_sai!r}"
        except ValueError as e:
            assert str(e) == "Số tài khoản phải gồm 9 đến 14 chữ số"

    for tien_sai in ["5000", "-10000", "10000.5", "abc", ""]:
        try:
            kiem_tra_giao_dich(tap, "0071000123457", tien_sai)
            assert False, f"Phải báo lỗi cho số tiền {tien_sai!r}"
        except ValueError as e:
            assert str(e) == "Số tiền phải là số nguyên từ 10000 trở lên"

    print("[PASS] Mục 1: Chuẩn hóa & Kiểm tra giao dịch")


def muc_2_them_tai_khoan():
    tap = tao_tap_tra_cuu(make_blacklist())
    moi = them_tai_khoan(tap, "8888-9999-0000")
    assert moi == "888899990000"
    assert "888899990000" in tap

    # Bẫy 3: thêm trùng viết kiểu khác
    try:
        them_tai_khoan(tap, "8888 9999 0000")
        assert False, "Phải từ chối thêm trùng"
    except ValueError as e:
        assert str(e) == "Tài khoản đã có trong danh sách cảnh báo"

    print("[PASS] Mục 2: Thêm tài khoản cảnh báo & chống trùng")


def muc_3_kiem_tra_lo_va_hieu_nang():
    tap = tao_tap_tra_cuu(make_blacklist())
    tong, bi_chan = kiem_tra_lo(
        tap,
        "0071000123457, 1903-5566-7788, 1020 0011 2233, 9999999999",
    )
    assert tong == 4
    assert bi_chan == ["190355667788", "102000112233"]

    # Bẫy 5: lô 100.000 số trên danh sách 200.000 số trong 2 giây
    tap_lon = {f"{1000000000 + i}" for i in range(200000)}
    lo_lon = [f"{1000000000 + i * 2}" for i in range(100000)]
    bat_dau = time.perf_counter()
    tong_lon, bi_chan_lon = kiem_tra_lo(tap_lon, lo_lon)
    thoi_gian = time.perf_counter() - bat_dau
    assert tong_lon == 100000
    assert len(bi_chan_lon) == 100000
    assert thoi_gian < 2.0, f"Quá chậm: {thoi_gian:.2f}s"

    print(f"[PASS] Mục 3: Kiểm tra lô & hiệu năng lô lớn ({thoi_gian:.3f}s)")


def muc_4_do_thoi_gian():
    kq = do_thoi_gian((10000, 20000, 40000), 2000)
    assert len(kq) == 3
    for n, list_ms, set_ms in kq:
        assert list_ms > set_ms
    print("[PASS] Mục 4: Đo thời gian list và set")
    for n, list_ms, set_ms in kq:
        print(f"       {n} | {list_ms:.1f} ms | {set_ms:.2f} ms")


def muc_5_chay_cli():
    dau_vao = "\n".join(
        [
            "1",
            "1903 5566 7788",
            "500000",
            "1",
            "0071000123457",
            "2000000",
            "1",
            "0071000123457",
            "5000",
            "1",
            "1903-5566",
            "100000",
            "2",
            "1903-5566-7788",
            "2",
            "7777 8888 9999",
            "3",
            "1903 5566 7788, 0071000123457, 7777-8888-9999",
            "9",
            "5",
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=dau_vao,
        text=True,
        capture_output=True,
        timeout=10,
    )
    assert proc.returncode == 0, f"main.py lỗi: {proc.stderr}"
    out = proc.stdout

    cac_chuoi_bat_buoc = [
        "CHẶN: tài khoản 190355667788 nằm trong danh sách cảnh báo",
        "Cho phép chuyển 2.000.000đ tới 0071000123457",
        "Lỗi: Số tiền phải là số nguyên từ 10000 trở lên",
        "Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số",
        "Lỗi: Tài khoản đã có trong danh sách cảnh báo",
        "Bị chặn: 2/3",
        "190355667788, 777788889999",
    ]
    for chuoi in cac_chuoi_bat_buoc:
        assert chuoi in out, f"Thiếu thông báo: {chuoi!r}"

    print("[PASS] Mục 5: Kiểm thử CLI main.py end-to-end")


if __name__ == "__main__":
    muc_1_chuan_hoa_va_kiem_tra_giao_dich()
    muc_2_them_tai_khoan()
    muc_3_kiem_tra_lo_va_hieu_nang()
    muc_4_do_thoi_gian()
    muc_5_chay_cli()
    print("\nTẤT CẢ 5/5 MỤC ĐỀU ĐẠT!")
