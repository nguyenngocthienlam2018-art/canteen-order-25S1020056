PHI_DONG_GOI = 7000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}     # mã món -> số lượng trong giỏ


def tim_mon(ma_mon):
    """Trả về dict món có mã ma_mon, không có thì trả về None."""
    for m in mon:
        if m["ma"] == ma_mon:
            return m
    return None


def them_vao_gio(ma_mon, so_luong):
    m = tim_mon(ma_mon)
    if m is None or so_luong <= 0:
        return False
    so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
    if so_luong_moi > m["con_lai"]:
        return False
    gio_hang[ma_mon] = so_luong_moi
    return True


def xem_gio_hang():
    """In từng món trong giỏ, trả về tổng tiền (chưa gồm phí đóng gói)."""
    tong = 0
    for ma_mon, so_luong in gio_hang.items():
        m = tim_mon(ma_mon)
        thanh_tien = m["gia"] * so_luong
        print(f"{m['ten']} x {so_luong} = {thanh_tien}")
        tong += thanh_tien
    return tong


def thanh_toan(tien_khach_dua):
    """Trả về tiền thừa; trả về -1 nếu giỏ trống hoặc khách đưa không đủ."""
    if not gio_hang:
        return -1
    phai_tra = xem_gio_hang() + PHI_DONG_GOI
    if tien_khach_dua < phai_tra:
        return -1
    for ma_mon, so_luong in gio_hang.items():
        tim_mon(ma_mon)["con_lai"] -= so_luong
    gio_hang.clear()
    return tien_khach_dua - phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
    them_vao_gio("M01", 2)
    them_vao_gio("M03", 1)
    print("Tổng tiền món:", xem_gio_hang())
    print("Tiền thừa:", thanh_toan(100000))