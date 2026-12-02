DU_LIEU_MAU = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    return [nv[:] for nv in DU_LIEU_MAU]


def format_staff(s):
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    ma_can_tim = code.strip().upper()
    chi_so = 0
    while chi_so < len(staff):
        if staff[chi_so][0].upper() == ma_can_tim:
            return staff[chi_so]
        chi_so += 1
    return None


def add_sales(staff, code, amount_text):
    ma = code.strip().upper()
    nhan_vien = find_staff(staff, ma)
    if nhan_vien is None:
        raise ValueError(f"Không có nhân viên {ma}")

    doanh_so_them = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    nhan_vien[2] += doanh_so_them
    return nhan_vien


def remove_staff(staff, code):
    ma = code.strip().upper()
    chi_so = 0
    while chi_so < len(staff):
        if staff[chi_so][0].upper() == ma:
            return staff.pop(chi_so)
        chi_so += 1
    raise ValueError(f"Không có nhân viên {ma}")


def ranking(staff):
    return sorted(staff, key=lambda nhan_vien: nhan_vien[2], reverse=True)


def best_and_worst(staff):
    if not staff:
        return None, None

    cao_nhat = staff[0]
    thap_nhat = staff[0]
    chi_so = 1
    while chi_so < len(staff):
        if staff[chi_so][2] > cao_nhat[2]:
            cao_nhat = staff[chi_so]
        if staff[chi_so][2] < thap_nhat[2]:
            thap_nhat = staff[chi_so]
        chi_so += 1
    return cao_nhat, thap_nhat


def count_kpi(staff, threshold_text):
    nguong = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    dem = 0
    chi_so = 0
    while chi_so < len(staff):
        if staff[chi_so][2] >= nguong:
            dem += 1
        chi_so += 1
    return dem


def average_sales(staff):
    if not staff:
        return None
    tong = 0
    chi_so = 0
    while chi_so < len(staff):
        tong += staff[chi_so][2]
        chi_so += 1
    return tong / len(staff)
