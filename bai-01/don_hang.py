DU_LIEU_MAU = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [don[:] for don in DU_LIEU_MAU]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    tong_tien = 0
    chi_so = 0
    while chi_so < len(orders):
        tong_tien += orders[chi_so][3]
        chi_so += 1
    return len(orders), tong_tien


def find_order(orders, code):
    ma_can_tim = code.strip().upper()
    so_lan_so_sanh = 0
    chi_so = 0
    while chi_so < len(orders):
        so_lan_so_sanh += 1
        if orders[chi_so][0].upper() == ma_can_tim:
            return orders[chi_so], so_lan_so_sanh
        chi_so += 1
    return None, so_lan_so_sanh


def add_order(orders, code, name, district, cod_text):
    ma_don = code.strip().upper()
    if not ma_don:
        raise ValueError("Mã đơn không được để trống")

    chi_so = 0
    while chi_so < len(orders):
        if orders[chi_so][0].upper() == ma_don:
            raise ValueError(f"Mã đơn {ma_don} đã tồn tại")
        chi_so += 1

    nguoi_nhan = name.strip()
    if not nguoi_nhan:
        raise ValueError("Người nhận không được để trống")

    quan = district.strip()
    if not quan:
        raise ValueError("Quận không được để trống")

    try:
        tien_thu_ho = int(cod_text.strip())
    except ValueError:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    if tien_thu_ho < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    don_moi = [ma_don, nguoi_nhan, quan, tien_thu_ho]
    orders.append(don_moi)
    return don_moi


def count_by_district(orders, district):
    quan_can_tim = district.strip().lower()
    dem = 0
    chi_so = 0
    while chi_so < len(orders):
        if orders[chi_so][2].strip().lower() == quan_can_tim:
            dem += 1
        chi_so += 1
    return dem
