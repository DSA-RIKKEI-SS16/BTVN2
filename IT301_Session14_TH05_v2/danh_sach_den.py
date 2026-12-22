"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Có sẵn. Danh sách tài khoản cảnh báo mẫu (có số viết kèm dấu cách, dấu gạch)."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456", "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số."""
    # Loại bỏ khoảng trắng và dấu gạch ngang
    cleaned = text.replace(" ", "").replace("-", "").strip()
    if not (cleaned.isascii() and cleaned.isdigit() and 9 <= len(cleaned) <= 14):
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    return cleaned


def build_index(accounts):
    """Set các số tài khoản đã chuẩn hóa (tạo một lần, tra nhiều lần)."""
    return {normalize_account(acc) for acc in accounts}


def check_transfer(index, account_text, amount_text):
    """Dòng kết quả kiểm tra một giao dịch."""
    account = normalize_account(account_text)

    # Kiểm tra số tiền: chỉ nhận số nguyên >= 10000
    amount_str = str(amount_text).strip()
    if not (amount_str.isascii() and amount_str.isdigit()):
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    amount = int(amount_str)
    if amount < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"
    return f"Cho phép chuyển {money(amount)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản cảnh báo; trả số đã chuẩn hóa."""
    account = normalize_account(account_text)
    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")
    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô số tài khoản cách nhau dấu phẩy; trả (số bị chặn, tổng số, list số bị chặn theo thứ tự)."""
    parts = batch_text.split(",")
    flagged = []
    for part in parts:
        # Gặp ô trống sẽ tự động báo ValueError qua normalize_account
        account = normalize_account(part)
        if account in index:
            flagged.append(account)
    return len(flagged), len(parts), flagged


def bench(sizes, queries=2000):
    """Mỗi n: (n, ms tra queries lần bằng `in` trên list, ms tra bằng `in` trên set). Dữ liệu dựng ngoài phần tính giờ."""
    results = []
    for n in sizes:
        # Dựng dữ liệu hoàn toàn ngoài phần tính giờ
        account_list = [f"{1000000000 + i}" for i in range(n)]
        account_set = set(account_list)

        half = queries // 2
        step = max(1, n // max(1, half))
        # Một nửa có trong danh sách (phân bố đều), một nửa không có trong danh sách
        targets = [f"{1000000000 + (i * step) % n}" for i in range(half)] + [
            f"{9000000000 + i}" for i in range(queries - half)
        ]

        # Chỉ đo các phép kiểm tra `in`
        list_seconds = timeit.timeit(
            lambda: sum(item in account_list for item in targets),
            number=1,
        )
        set_seconds = timeit.timeit(
            lambda: sum(item in account_set for item in targets),
            number=1,
        )

        results.append((n, list_seconds * 1000, set_seconds * 1000))
    return results
