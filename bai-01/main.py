from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district


def show_menu():
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    if not orders:
        print("Danh sách đơn đang trống.")
        return

    chi_so = 0
    while chi_so < len(orders):
        print(f"{chi_so + 1}. {format_order(orders[chi_so])}")
        chi_so += 1

    so_don, tong_tien = total_cod(orders)
    print(f"Tổng: {so_don} đơn, thu hộ {money(tong_tien)}")


def add_menu(orders):
    ma_nhap = input("Nhập mã đơn: ")
    ten_nhap = input("Nhập người nhận: ")
    quan_nhap = input("Nhập quận: ")
    tien_nhap = input("Nhập tiền thu hộ: ")

    try:
        don_moi = add_order(orders, ma_nhap, ten_nhap, quan_nhap, tien_nhap)
        print(f"Đã thêm đơn {don_moi[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def find_menu(orders):
    ma_nhap = input("Nhập mã đơn: ")
    don, so_lan = find_order(orders, ma_nhap)
    if don is not None:
        print(f"Tìm thấy: {format_order(don)} (đã so sánh {so_lan} mã).")
    else:
        print(f"Không tìm thấy đơn {ma_nhap.strip().upper()} (đã so sánh {so_lan} mã).")


def district_menu(orders):
    quan_nhap = input("Nhập tên quận: ")
    quan_sach = quan_nhap.strip()
    if not quan_sach:
        print("Lỗi: Quận không được để trống")
        return

    so_don = count_by_district(orders, quan_sach)
    print(f"Quận {quan_sach} có {so_don} đơn.")


def main():
    ds_don = make_orders()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                show_orders(ds_don)
            case "2":
                add_menu(ds_don)
            case "3":
                find_menu(ds_don)
            case "4":
                district_menu(ds_don)
            case "5":
                print("Đã lưu ca làm việc. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
