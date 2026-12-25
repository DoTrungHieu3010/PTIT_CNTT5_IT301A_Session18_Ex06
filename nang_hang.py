"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


_TIER_BY_KEY = {" ".join(name.split()).lower(): name for name in TIERS}


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    normalized = " ".join(text.split()).lower()
    # Tra bảng dict tốn O(1) trung bình
    tier = _TIER_BY_KEY.get(normalized)
    if tier is None:
        raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")
    return tier


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    clean_code = code.strip().upper()
    if not (len(clean_code) == 6 and clean_code.startswith("VN")
            and clean_code[2:].isascii() and clean_code[2:].isdigit()):
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    for item in waitlist:
        if item[0] == clean_code:
            raise ValueError(f"Hành khách đã trong danh sách chờ: {clean_code}")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên hành khách không được để trống")

    clean_tier = check_tier(tier_text)

    try:
        points = int(points_text.strip())
    except ValueError:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    if not (0 <= points <= 10000000):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    clean_time = time_text.strip()
    if not (len(clean_time) == 5 and clean_time[2] == ":"
            and clean_time[:2].isascii() and clean_time[:2].isdigit()
            and clean_time[3:].isascii() and clean_time[3:].isdigit()):
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    hour, minute = int(clean_time[:2]), int(clean_time[3:])
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((clean_code, clean_name, clean_tier, points, clean_time))
    return clean_code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    # Đổi hạng thẻ qua TIER_RANK trong O(1), đổi dấu điểm để xếp điểm cao trước
    return sorted(waitlist, key=lambda row: (TIER_RANK[row[2]], -row[3], row[4], row[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    total = len(waitlist)
    if total == 0:
        raise ValueError("Danh sách chờ đang trống")
    try:
        seats = int(seats_text.strip())
    except ValueError:
        raise ValueError(f"Số ghế phải từ 1 đến {total}")
    if not (1 <= seats <= total):
        raise ValueError(f"Số ghế phải từ 1 đến {total}")

    upgraded = priority_list(waitlist)[:seats]
    # Dùng set mã để lọc người còn lại trong O(n), giữ nguyên thứ tự đăng ký chờ
    upgraded_codes = {row[0] for row in upgraded}
    waitlist[:] = [row for row in waitlist if row[0] not in upgraded_codes]
    return upgraded
