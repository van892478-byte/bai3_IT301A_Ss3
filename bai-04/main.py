from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

THONG_BAO_RONG = "Chưa có nhân viên nào."


def show_menu():
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    chi_so = 0
    while chi_so < len(rows):
        print(f"{chi_so + 1}. {format_staff(rows[chi_so])}")
        chi_so += 1


def view_menu(staff):
    if not staff:
        print(THONG_BAO_RONG)
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    lua_chon = input("Chọn cách xem: ").strip()

    match lua_chon:
        case "1":
            print_rows(staff)
        case "2":
            print_rows(ranking(staff))
        case _:
            print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    lua_chon = input("Chọn thao tác: ").strip()

    match lua_chon:
        case "1":
            ma_nhap = input("Mã nhân viên: ")
            tien_nhap = input("Doanh số đơn mới (triệu): ")
            try:
                nhan_vien = add_sales(staff, ma_nhap, tien_nhap)
                print(f"Đã cập nhật: {format_staff(nhan_vien)}")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        case "2":
            ma_nhap = input("Mã nhân viên cần xóa: ")
            try:
                nhan_vien = remove_staff(staff, ma_nhap)
                print(f"Đã xóa {nhan_vien[0]} - {nhan_vien[1]}. Còn {len(staff)} nhân viên.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        case _:
            print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    if not staff:
        print(THONG_BAO_RONG)
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    lua_chon = input("Chọn thống kê: ").strip()

    match lua_chon:
        case "1":
            nguong_nhap = input("Ngưỡng KPI (triệu): ")
            try:
                so_dat = count_kpi(staff, nguong_nhap)
                nguong = int(nguong_nhap.strip())
                print(f"Đạt KPI {nguong} triệu: {so_dat}/{len(staff)} nhân viên.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        case "2":
            trung_binh = average_sales(staff)
            chuoi_tb = f"{trung_binh:.1f}".replace(".", ",")
            print(f"Doanh số trung bình: {chuoi_tb} triệu.")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    ds_nhan_vien = make_staff()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                view_menu(ds_nhan_vien)
            case "2":
                update_menu(ds_nhan_vien)
            case "3":
                cao_nhat, thap_nhat = best_and_worst(ds_nhan_vien)
                if cao_nhat is None:
                    print(THONG_BAO_RONG)
                else:
                    print(f"Cao nhất: {format_staff(cao_nhat)}")
                    print(f"Thấp nhất: {format_staff(thap_nhat)}")
            case "4":
                stats_menu(ds_nhan_vien)
            case "5":
                print("Đã chốt bảng doanh số. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
