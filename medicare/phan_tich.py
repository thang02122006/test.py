"""Câu 1: Phân tích độ phức tạp thuật toán (KHÔNG SỬA FILE NÀY)."""


def dem_bn_uu_tien(ds):
    """Đếm số bệnh nhân từ 65 tuổi trở lên."""
    dem = 0
    for bn in ds:
        if bn["tuoi"] >= 65:
            dem += 1
    return dem


def co_trung_so_bhyt(ds):
    """Kiểm tra có hai bệnh nhân nào trùng mã BHYT hay không."""
    n = len(ds)
    for i in range(n):
        for j in range(i + 1, n):
            if ds[i]["bhyt"] == ds[j]["bhyt"]:
                return True
    return False


def lay_bn_cuoi(ds):
    """Trả về mã bệnh nhân cuối danh sách, rỗng trả None."""
    if len(ds) == 0:
        return None
    return ds[-1]["ma"]
