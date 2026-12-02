import timeit

DU_LIEU_HE_THONG = [["VP1001", 150000], ["VP1002", 2300000], ["VP1003", 89000], ["VP1005", 560000], ["VP1006", 1200000]]
DU_LIEU_NGAN_HANG = [["VP1006", 1200000], ["VP1001", 150000], ["VP1003", 98000], ["VP1004", 45000], ["VP1002", 2300000]]


def make_books():
    return [gd[:] for gd in DU_LIEU_HE_THONG], [gd[:] for gd in DU_LIEU_NGAN_HANG]


def make_big_books(n):
    he_thong = [[f"VP{(chi_so * 7919) % (n + 17):07d}", 10000 + chi_so] for chi_so in range(n)]
    ngan_hang = [[ma, tien + (1 if chi_so % 97 == 0 else 0)] for chi_so, (ma, tien) in enumerate(he_thong) if chi_so % 50]
    ngan_hang.reverse()
    return he_thong, ngan_hang


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_tx(book, code_text, amount_text):
    ma_gd = code_text.strip().upper()
    if not (ma_gd.startswith("VP") and len(ma_gd) >= 6 and ma_gd[2:].isdigit()):
        raise ValueError("Mã giao dịch phải gồm VP và 4 chữ số trở lên")

    chi_so = 0
    while chi_so < len(book):
        if book[chi_so][0] == ma_gd:
            raise ValueError(f"Mã {ma_gd} đã có trong sổ")
        chi_so += 1

    try:
        so_tien = int(amount_text.strip())
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương")

    if so_tien <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    giao_dich_moi = [ma_gd, so_tien]
    book.append(giao_dich_moi)
    return giao_dich_moi


def summary(book):
    tong_tien = 0
    chi_so = 0
    while chi_so < len(book):
        tong_tien += book[chi_so][1]
        chi_so += 1
    return len(book), tong_tien


def reconcile_v1(system, bank):
    chi_he_thong = []
    chi_ngan_hang = []
    lech_tien = []

    chi_so_ht = 0
    while chi_so_ht < len(system):
        ma_ht = system[chi_so_ht][0]
        tien_ht = system[chi_so_ht][1]
        tim_thay = False
        chi_so_nh = 0
        while chi_so_nh < len(bank):
            if bank[chi_so_nh][0] == ma_ht:
                tim_thay = True
                if tien_ht != bank[chi_so_nh][1]:
                    lech_tien.append((ma_ht, tien_ht, bank[chi_so_nh][1]))
                break
            chi_so_nh += 1
        if not tim_thay:
            chi_he_thong.append(ma_ht)
        chi_so_ht += 1

    chi_so_nh = 0
    while chi_so_nh < len(bank):
        ma_nh = bank[chi_so_nh][0]
        tim_thay = False
        chi_so_ht = 0
        while chi_so_ht < len(system):
            if system[chi_so_ht][0] == ma_nh:
                tim_thay = True
                break
            chi_so_ht += 1
        if not tim_thay:
            chi_ngan_hang.append(ma_nh)
        chi_so_nh += 1

    chi_he_thong.sort()
    chi_ngan_hang.sort()
    lech_tien.sort()
    return chi_he_thong, chi_ngan_hang, lech_tien


def reconcile_v2(system, bank):
    he_thong_sx = sorted(system)
    ngan_hang_sx = sorted(bank)

    chi_he_thong = []
    chi_ngan_hang = []
    lech_tien = []

    chi_so_ht = 0
    chi_so_nh = 0
    so_luong_ht = len(he_thong_sx)
    so_luong_nh = len(ngan_hang_sx)

    while chi_so_ht < so_luong_ht and chi_so_nh < so_luong_nh:
        ma_ht, tien_ht = he_thong_sx[chi_so_ht]
        ma_nh, tien_nh = ngan_hang_sx[chi_so_nh]

        if ma_ht == ma_nh:
            if tien_ht != tien_nh:
                lech_tien.append((ma_ht, tien_ht, tien_nh))
            chi_so_ht += 1
            chi_so_nh += 1
        elif ma_ht < ma_nh:
            chi_he_thong.append(ma_ht)
            chi_so_ht += 1
        else:
            chi_ngan_hang.append(ma_nh)
            chi_so_nh += 1

    while chi_so_ht < so_luong_ht:
        chi_he_thong.append(he_thong_sx[chi_so_ht][0])
        chi_so_ht += 1

    while chi_so_nh < so_luong_nh:
        chi_ngan_hang.append(ngan_hang_sx[chi_so_nh][0])
        chi_so_nh += 1

    return chi_he_thong, chi_ngan_hang, lech_tien


def benchmark(sizes, number=1):
    ket_qua = []
    chi_so = 0
    while chi_so < len(sizes):
        kich_co = sizes[chi_so]
        so_ht, so_nh = make_big_books(kich_co)
        tg_1 = timeit.timeit(lambda: reconcile_v1(so_ht, so_nh), number=number) * 1000 / number
        tg_2 = timeit.timeit(lambda: reconcile_v2(so_ht, so_nh), number=number) * 1000 / number
        ket_qua.append((kich_co, tg_1, tg_2))
        chi_so += 1
    return ket_qua
