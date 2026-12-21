"""Câu 3 & Câu 4: Quản lý hồ sơ khám bệnh có Hoàn tác / Làm lại bằng 2 Stack."""


class QuanLyHoSo:
    def __init__(self):
        self.ds_ho_so = []
        self._lich_su = []
        self._lam_lai = []

    def them_ho_so(self, ma):
        """Thêm mã hồ sơ vào cuối danh sách, ghi ("them", ma), xóa _lam_lai, trả True."""
        # HOAN_THIEN (Câu 3a & Câu 4c)
        self.ds_ho_so.append(ma)
        self._lich_su.append(("them",ma))
        self._lam_lai.clear()
        return True

    def xoa_ho_so(self, ma):
        """Xóa lần xuất hiện đầu của ma, ghi ("xoa", ma, vi_tri), xóa _lam_lai, trả True.
        Không thấy trả False (không ghi lịch sử, không xóa _lam_lai)."""
        # HOAN_THIEN (Câu 3b & Câu 4c)
        if ma not in self.ds_ho_so:
            return False
        vi_tri = self.ds_ho_so.index(ma)
        self.ds_ho_so.pop(vi_tri)
        self._lich_su.append(("xoa",ma,vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Lấy thao tác gần nhất từ _lich_su, khôi phục ds_ho_so, đẩy vào _lam_lai, trả ma.
        Rỗng trả None."""
        # HOAN_THIEN (Câu 3c & Câu 4a)
        if len(self._lich_su) == 0:
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "them":
            self.ds_ho_so.pop()
        else:
            self.ds_ho_so.insert(thao_tac[2],thao_tac[1])
        self._lam_lai.append(thao_tac)
        return thao_tac[1]

    def lam_lai(self):
        """Lấy thao tác từ _lam_lai, thực hiện lại (KHÔNG gọi them_ho_so/xoa_ho_so), đẩy vào _lich_su, trả ma.
        Rỗng trả None."""
        # HOAN_THIEN (Câu 4b)
        if len(self._lam_lai) == 0:
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "them":
            self.ds_ho_so.append(thao_tac[1])
        else:
            self.ds_ho_so.pop(thao_tac[2])
        self._lich_su.append(thao_tac)
        return thao_tac[1]
