import copy
import unittest

import app

MON_BAN_DAU = copy.deepcopy(app.mon)


class TestCanteen(unittest.TestCase):
    def setUp(self):
        # Mỗi test bắt đầu với giỏ rỗng và kho như ban đầu
        app.gio_hang.clear()
        app.mon[:] = copy.deepcopy(MON_BAN_DAU)

    # --- Tính năng 1 ---
    def test_them_mon_hop_le(self):
        self.assertTrue(app.them_vao_gio("M01", 2))
        self.assertEqual(app.gio_hang, {"M01": 2})

    def test_them_mon_da_co_thi_cong_don(self):
        app.them_vao_gio("M01", 2)
        self.assertTrue(app.them_vao_gio("M01", 3))
        self.assertEqual(app.gio_hang, {"M01": 5})

    def test_them_mon_khong_ton_tai(self):
        self.assertFalse(app.them_vao_gio("M99", 1))
        self.assertEqual(app.gio_hang, {})

    def test_them_vuot_so_con_lai_giu_nguyen_gio(self):
        app.them_vao_gio("M02", 4)
        self.assertFalse(app.them_vao_gio("M02", 2))   # 4 + 2 = 6 > 5
        self.assertEqual(app.gio_hang, {"M02": 4})

    def test_them_dung_bang_so_con_lai(self):
        self.assertTrue(app.them_vao_gio("M02", 5))     # biên: bằng 5 vẫn được

    # --- Tính năng 2 ---
    def test_xem_gio_trong(self):
        self.assertEqual(app.xem_gio_hang(), 0)

    def test_xem_gio_tinh_tong(self):
        app.them_vao_gio("M01", 2)   # 30000
        app.them_vao_gio("M03", 3)   # 15000
        self.assertEqual(app.xem_gio_hang(), 45000)


if __name__ == "__main__":
    unittest.main()