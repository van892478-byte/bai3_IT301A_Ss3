from doi_soat import make_books, money, add_tx, summary, reconcile_v1, reconcile_v2, benchmark

DS_CO = (1000, 2000, 4000)


def show_menu():
    print()
    print("===== VNPAY - ĐỐI SOÁT CUỐI NGÀY =====")
    print("1. Xem tóm tắt hai sổ")
    print("2. Thêm giao dịch")
    print("3. Đối soát")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def print_result(result):
    chi_he_thong, chi_ngan_hang, lech_tien = result

    chuoi_ht = ", ".join(chi_he_thong) if chi_he_thong else "(không có)"
    chuoi_nh = ", ".join(chi_ngan_hang) if chi_ngan_hang else "(không có)"

    if lech_tien:
        ds_lech = []
        chi_so = 0
        while chi_so < len(lech_tien):
            ma_gd, tien_ht, tien_nh = lech_tien[chi_so]
            ds_lech.append(f"{ma_gd} hệ thống {money(tien_ht)}, ngân hàng {money(tien_nh)}")
            chi_so += 1
        chuoi_lech = ", ".join(ds_lech)
    else:
        chuoi_lech = "(không có)"

    print(f"Chỉ có ở hệ thống: {chuoi_ht}")
    print(f"Chỉ có ở ngân hàng: {chuoi_nh}")
    print(f"Lệch số tiền: {chuoi_lech}")


def add_menu(system, bank):
    print("1. Sổ hệ thống  2. Sao kê ngân hàng")
    lua_chon = input("Chọn sổ: ").strip()

    match lua_chon:
        case "1":
            so = system
        case "2":
            so = bank
        case _:
            print("Lựa chọn không hợp lệ.")
            return

    ma_nhap = input("Nhập mã giao dịch: ")
    tien_nhap = input("Nhập số tiền: ")
    try:
        giao_dich = add_tx(so, ma_nhap, tien_nhap)
        print(f"Đã thêm {giao_dich[0]} {money(giao_dich[1])}. Sổ có {len(so)} giao dịch.")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def reconcile_menu(system, bank):
    print("1. Giải pháp 1  2. Giải pháp 2")
    lua_chon = input("Chọn giải pháp: ").strip()

    match lua_chon:
        case "1":
            ket_qua = reconcile_v1(system, bank)
            print_result(ket_qua)
        case "2":
            ket_qua = reconcile_v2(system, bank)
            print_result(ket_qua)
        case _:
            print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    ds_ket_qua = benchmark(DS_CO)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    tg1_truoc = None
    tg2_truoc = None
    chi_so = 0
    while chi_so < len(ds_ket_qua):
        kich_co, tg_1, tg_2 = ds_ket_qua[chi_so]
        if tg1_truoc is None:
            cot_1 = f"{tg_1:.1f}"
            cot_2 = f"{tg_2:.1f}"
        else:
            ti_le_1 = tg_1 / tg1_truoc if tg1_truoc > 0 else 0.0
            ti_le_2 = tg_2 / tg2_truoc if tg2_truoc > 0 else 0.0
            cot_1 = f"{tg_1:.1f} (x{ti_le_1:.1f})"
            cot_2 = f"{tg_2:.1f} (x{ti_le_2:.1f})"
        print(f"{kich_co} | {cot_1} | {cot_2}")
        tg1_truoc = tg_1
        tg2_truoc = tg_2
        chi_so += 1


def main():
    so_ht, so_nh = make_books()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                sl_ht, tong_ht = summary(so_ht)
                sl_nh, tong_nh = summary(so_nh)
                print(f"Hệ thống: {sl_ht} giao dịch, tổng {money(tong_ht)}")
                print(f"Ngân hàng: {sl_nh} giao dịch, tổng {money(tong_nh)}")
            case "2":
                add_menu(so_ht, so_nh)
            case "3":
                reconcile_menu(so_ht, so_nh)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã lưu biên bản đối soát. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
