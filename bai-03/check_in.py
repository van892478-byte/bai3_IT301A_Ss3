DU_LIEU_MAU = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
GIOI_HAN_HANH_LY = 20


def make_passengers():
    return [hk[:] for hk in DU_LIEU_MAU]


def format_passenger(p):
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    ma = text.strip().upper()
    if not (len(ma) == 5 and "A" <= ma[0] <= "Z" and "A" <= ma[1] <= "Z" and ma[2:].isdigit()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return ma


def parse_count(text):
    try:
        so_luong = int(text.strip())
    except ValueError:
        raise ValueError("Số hành khách phải là số nguyên dương")
    if so_luong <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return so_luong


def first_k(passengers, k):
    ket_qua = []
    chi_so = 0
    while chi_so < len(passengers) and chi_so < k:
        ket_qua.append(passengers[chi_so])
        chi_so += 1
    return ket_qua


def last_k(passengers, k):
    if k <= 0:
        return []
    ket_qua = []
    bat_dau = len(passengers) - k
    if bat_dau < 0:
        bat_dau = 0
    chi_so = bat_dau
    while chi_so < len(passengers):
        ket_qua.append(passengers[chi_so])
        chi_so += 1
    return ket_qua


def find_linear(passengers, code):
    ma_can_tim = code.strip().upper()
    so_lan = 0
    chi_so = 0
    while chi_so < len(passengers):
        so_lan += 1
        if passengers[chi_so][0] == ma_can_tim:
            return passengers[chi_so], so_lan
        chi_so += 1
    return None, so_lan


def find_early_stop(passengers, code):
    ma_can_tim = code.strip().upper()
    so_lan = 0
    chi_so = 0
    while chi_so < len(passengers):
        so_lan += 1
        if passengers[chi_so][0] == ma_can_tim:
            return passengers[chi_so], so_lan
        if passengers[chi_so][0] > ma_can_tim:
            return None, so_lan
        chi_so += 1
    return None, so_lan


def check_in(passengers, code_text, name, kg_text):
    ma = normalize_code(code_text)

    chi_so = 0
    while chi_so < len(passengers):
        if passengers[chi_so][0] == ma:
            raise ValueError(f"Mã đặt chỗ {ma} đã check-in")
        chi_so += 1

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
    chi_so = 0
    while chi_so < len(passengers):
        if passengers[chi_so][0] > ma:
            vi_tri = chi_so
            break
        chi_so += 1

    passengers.insert(vi_tri, [ma, ho_ten, hanh_ly])
    return vi_tri + 1


def baggage_stats(passengers):
    tong_kg = 0
    so_vuot = 0
    chi_so = 0
    while chi_so < len(passengers):
        tong_kg += passengers[chi_so][2]
        if passengers[chi_so][2] > GIOI_HAN_HANH_LY:
            so_vuot += 1
        chi_so += 1
    return tong_kg, so_vuot
