"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""
from check_in import (make_passengers, format_passenger, normalize_code, parse_count, first_k, last_k,
                      find_linear, find_early_stop, check_in, baggage_stats, BAGGAGE_LIMIT)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    """In mỗi hành khách một dòng "<số thứ tự>. <thông tin>"."""
    for stt, hanh_khach in enumerate(passengers, start=1):
        print(f"{stt}. {format_passenger(hanh_khach)}")


def view_menu(passengers):
    """Chức năng 1, menu phụ: 1 toàn bộ, 2 k người đầu, 3 k người cuối (hỏi k)."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    lua_chon = input("Chọn cách xem: ").strip()

    if lua_chon == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif lua_chon == "2" or lua_chon == "3":
        so_nhap = input("Số hành khách: ")
        try:
            k = parse_count(so_nhap)
        except ValueError as loi:
            print(f"Lỗi: {loi}")
            return

        if lua_chon == "2":
            print_list(first_k(passengers, k))
        else:
            print_list(last_k(passengers, k))
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Chức năng 2: hỏi mã, họ tên, hành lý; in vị trí trong danh sách hoặc "Lỗi: <thông báo>"."""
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
    """Chức năng 3, menu phụ: 1 tìm tuần tự, 2 tìm có dừng sớm; in kết quả kèm số lần so sánh."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    lua_chon = input("Chọn cách tìm: ").strip()

    if lua_chon != "1" and lua_chon != "2":
        print("Lựa chọn không hợp lệ.")
        return

    ma_nhap = input("Mã đặt chỗ: ")
    ma_hien_thi = ma_nhap.strip().upper()

    if lua_chon == "1":
        hanh_khach, so_lan = find_linear(passengers, ma_nhap)
        if hanh_khach is not None:
            print(f"Tìm tuần tự: {format_passenger(hanh_khach)} (so sánh {so_lan} mã).")
        else:
            print(f"Tìm tuần tự: không có {ma_hien_thi} (so sánh {so_lan} mã).")
    else:
        hanh_khach, so_lan = find_early_stop(passengers, ma_nhap)
        if hanh_khach is not None:
            print(f"Tìm có dừng sớm: {format_passenger(hanh_khach)} (so sánh {so_lan} mã).")
        else:
            print(f"Tìm có dừng sớm: không có {ma_hien_thi} (so sánh {so_lan} mã).")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    passengers = make_passengers()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        if lua_chon == "1":
            view_menu(passengers)
        elif lua_chon == "2":
            checkin_menu(passengers)
        elif lua_chon == "3":
            find_menu(passengers)
        elif lua_chon == "4":
            tong_kg, so_vuot = baggage_stats(passengers)
            print(f"Tổng hành lý: {tong_kg} kg. Vượt {BAGGAGE_LIMIT} kg: {so_vuot} hành khách.")
        elif lua_chon == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
