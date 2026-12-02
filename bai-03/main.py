from check_in import (make_passengers, format_passenger, normalize_code, parse_count, first_k, last_k,
                      find_linear, find_early_stop, check_in, baggage_stats, GIOI_HAN_HANH_LY)


def show_menu():
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    chi_so = 0
    while chi_so < len(passengers):
        print(f"{chi_so + 1}. {format_passenger(passengers[chi_so])}")
        chi_so += 1


def view_menu(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    lua_chon = input("Chọn cách xem: ").strip()

    match lua_chon:
        case "1":
            print_list(passengers)
            print(f"Tổng: {len(passengers)} hành khách")
        case "2" | "3":
            so_nhap = input("Số hành khách: ")
            try:
                so_nguoi = parse_count(so_nhap)
            except ValueError as loi:
                print(f"Lỗi: {loi}")
                return

            if lua_chon == "2":
                print_list(first_k(passengers, so_nguoi))
            else:
                print_list(last_k(passengers, so_nguoi))
        case _:
            print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    ma_nhap = input("Mã đặt chỗ: ")
    ten_nhap = input("Họ tên: ")
    kg_nhap = input("Hành lý (kg): ")

    try:
        vi_tri = check_in(passengers, ma_nhap, ten_nhap, kg_nhap)
        ma_chuan = normalize_code(ma_nhap)
        print(f"Đã check-in {ma_chuan} ở vị trí {vi_tri}/{len(passengers)}.")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def find_menu(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    lua_chon = input("Chọn cách tìm: ").strip()

    match lua_chon:
        case "1":
            ma_nhap = input("Mã đặt chỗ: ")
            ma_hien_thi = ma_nhap.strip().upper()
            hanh_khach, so_lan = find_linear(passengers, ma_nhap)
            if hanh_khach is not None:
                print(f"Tìm tuần tự: {format_passenger(hanh_khach)} (so sánh {so_lan} mã).")
            else:
                print(f"Tìm tuần tự: không có {ma_hien_thi} (so sánh {so_lan} mã).")
        case "2":
            ma_nhap = input("Mã đặt chỗ: ")
            ma_hien_thi = ma_nhap.strip().upper()
            hanh_khach, so_lan = find_early_stop(passengers, ma_nhap)
            if hanh_khach is not None:
                print(f"Tìm có dừng sớm: {format_passenger(hanh_khach)} (so sánh {so_lan} mã).")
            else:
                print(f"Tìm có dừng sớm: không có {ma_hien_thi} (so sánh {so_lan} mã).")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    ds_hanh_khach = make_passengers()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                view_menu(ds_hanh_khach)
            case "2":
                checkin_menu(ds_hanh_khach)
            case "3":
                find_menu(ds_hanh_khach)
            case "4":
                tong_kg, so_vuot = baggage_stats(ds_hanh_khach)
                print(f"Tổng hành lý: {tong_kg} kg. Vượt {GIOI_HAN_HANH_LY} kg: {so_vuot} hành khách.")
            case "5":
                print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
