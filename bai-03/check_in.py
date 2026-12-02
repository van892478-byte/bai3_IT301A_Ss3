"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    ma = text.strip().upper()
    if not (len(ma) == 5 and "A" <= ma[0] <= "Z" and "A" <= ma[1] <= "Z" and ma[2:].isdigit()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return ma


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    try:
        so = int(text.strip())
    except ValueError:
        raise ValueError("Số hành khách phải là số nguyên dương")
    if so <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return so


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return passengers[:k]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    ma_can_tim = code.strip().upper()
    so_lan = 0
    for hanh_khach in passengers:
        so_lan += 1
        if hanh_khach[0] == ma_can_tim:
            return hanh_khach, so_lan
    return None, so_lan


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    ma_can_tim = code.strip().upper()
    so_lan = 0
    for hanh_khach in passengers:
        so_lan += 1
        if hanh_khach[0] == ma_can_tim:
            return hanh_khach, so_lan
        if hanh_khach[0] > ma_can_tim:
            return None, so_lan
    return None, so_lan


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    ma = normalize_code(code_text)

    for hanh_khach in passengers:
        if hanh_khach[0] == ma:
            raise ValueError(f"Mã đặt chỗ {ma} đã check-in")

    ho_ten = name.strip()
    if not ho_ten:
        raise ValueError("Họ tên không được để trống")

    try:
        hanh_ly = int(kg_text.strip())
    except ValueError:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    if hanh_ly < 0 or hanh_ly > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    vi_tri = len(passengers)
    for idx in range(len(passengers)):
        if passengers[idx][0] > ma:
            vi_tri = idx
            break

    passengers.insert(vi_tri, [ma, ho_ten, hanh_ly])
    return vi_tri + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    tong_kg = 0
    so_vuot = 0
    for hanh_khach in passengers:
        tong_kg += hanh_khach[2]
        if hanh_khach[2] > BAGGAGE_LIMIT:
            so_vuot += 1
    return tong_kg, so_vuot
