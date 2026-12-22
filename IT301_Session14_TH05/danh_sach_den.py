"""Module nghiệp vụ: Hệ thống kiểm tra tài khoản cảnh báo lừa đảo VietinBank."""

import timeit


# --- CÁC HÀM CÓ SẴN ---
def make_blacklist():
    """Tạo danh sách mẫu các tài khoản cảnh báo lừa đảo."""
    return [
        "190355667788",
        "102000112233",
        "0071000999888",
        "97041512345678",
        "110000887766",
    ]


def money(amount):
    """Định dạng số tiền theo chuẩn Việt Nam (dấu chấm ngăn cách hàng nghìn)."""
    return f"{int(amount):,}".replace(",", ".")


# --- CÁC HÀM NGHIỆP VỤ ---
def chuan_hoa_tai_khoan(so_tai_khoan):
    """Bỏ dấu cách, dấu gạch ngang và kiểm tra số tài khoản hợp lệ (9-14 chữ số).

    Ném ValueError nếu số tài khoản không hợp lệ.
    """
    if not isinstance(so_tai_khoan, str):
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")

    da_chuan_hoa = so_tai_khoan.replace(" ", "").replace("-", "").strip()
    if not (da_chuan_hoa.isdigit() and 9 <= len(da_chuan_hoa) <= 14):
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    return da_chuan_hoa


def kiem_tra_so_tien(so_tien):
    """Kiểm tra số tiền là số nguyên từ 10000 trở lên.

    Ném ValueError nếu số tiền không hợp lệ.
    """
    if isinstance(so_tien, bool):
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    if isinstance(so_tien, int):
        gia_tri = so_tien
    elif isinstance(so_tien, str):
        chuoi = so_tien.strip()
        # Chỉ chấp nhận chuỗi chữ số nguyên dương (không dấu thập phân, không dấu âm)
        if not chuoi.isdigit():
            raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
        gia_tri = int(chuoi)
    else:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    if gia_tri < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    return gia_tri


def tao_tap_tra_cuu(danh_sach):
    """Dựng tập hợp (set) các số tài khoản đã chuẩn hóa để tra cứu O(1)."""
    tap_tra_cuu = set()
    for so_tk in danh_sach:
        tap_tra_cuu.add(chuan_hoa_tai_khoan(so_tk))
    return tap_tra_cuu


def kiem_tra_giao_dich(tap_canh_bao, so_tai_khoan, so_tien):
    """Kiểm tra một giao dịch chuyển tiền.

    Trả về tuple (duoc_phep: bool, thong_bao: str).
    Ném ValueError nếu số tài khoản hoặc số tiền không hợp lệ.
    """
    tk_chuan = chuan_hoa_tai_khoan(so_tai_khoan)
    tien_hop_le = kiem_tra_so_tien(so_tien)

    if tk_chuan in tap_canh_bao:
        return (
            False,
            f"CHẶN: tài khoản {tk_chuan} nằm trong danh sách cảnh báo",
        )
    return (
        True,
        f"Cho phép chuyển {money(tien_hop_le)}đ tới {tk_chuan}",
    )


def them_tai_khoan(tap_canh_bao, so_tai_khoan):
    """Thêm một tài khoản vào tập cảnh báo.

    Trả về số tài khoản đã chuẩn hóa.
    Ném ValueError nếu số tài khoản sai định dạng hoặc đã tồn tại.
    """
    tk_chuan = chuan_hoa_tai_khoan(so_tai_khoan)
    if tk_chuan in tap_canh_bao:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")
    tap_canh_bao.add(tk_chuan)
    return tk_chuan


def kiem_tra_lo(tap_canh_bao, danh_sach_so):
    """Kiểm tra một lô tài khoản (nhận chuỗi cách nhau dấu phẩy hoặc iterable).

    Trả về tuple (tong_so: int, danh_sach_bi_chan: list[str]) theo đúng thứ tự nhập.
    Ném ValueError nếu danh sách rỗng hoặc có số tài khoản không hợp lệ.
    """
    if isinstance(danh_sach_so, str):
        cac_muc = [muc.strip() for muc in danh_sach_so.split(",") if muc.strip()]
    else:
        cac_muc = list(danh_sach_so)

    if not cac_muc:
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")

    bi_chan = []
    for muc in cac_muc:
        tk_chuan = chuan_hoa_tai_khoan(muc)
        if tk_chuan in tap_canh_bao:
            bi_chan.append(tk_chuan)

    return len(cac_muc), bi_chan


def do_thoi_gian(cac_kich_thuoc=(10000, 20000, 40000), so_lan_tra=2000):
    """Đo thời gian tra cứu bằng toán tử `in` trên list và set dùng timeit.

    Dữ liệu được dựng hoàn toàn ngoài phần tính giờ.
    Trả về danh sách tuple: [(n, list_ms, set_ms), ...].
    """
    ket_qua = []
    for n in cac_kich_thuoc:
        # Dựng dữ liệu ngoài phần tính giờ
        ds_list = [f"{1000000000 + i}" for i in range(n)]
        ds_set = set(ds_list)

        # Tạo danh sách cần tra (một nửa có trong danh sách, một nửa không có)
        nua = so_lan_tra // 2
        buoc = max(1, n // max(1, nua))
        ds_can_tra = [f"{1000000000 + (i * buoc) % n}" for i in range(nua)] + [
            f"{9000000000 + i}" for i in range(so_lan_tra - nua)
        ]

        # Chỉ đo các lần tra cứu bằng `in`
        t_list = timeit.timeit(
            lambda: [tk in ds_list for tk in ds_can_tra],
            number=1,
        )
        t_set = timeit.timeit(
            lambda: [tk in ds_set for tk in ds_can_tra],
            number=1,
        )

        ket_qua.append((n, t_list * 1000, t_set * 1000))
    return ket_qua
