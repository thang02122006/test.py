"""Câu 5: Bài toán đệ quy và sửa lỗi kiểm tra mã hồ sơ đối xứng.

KHÔNG dùng vòng lặp for/while, list comprehension, map(), reduce(), sum().
"""


def tong_vien_phi(ds_phi):
    """Tính tổng viện phí trong danh sách ds_phi bằng ĐỆ QUY.
    Ví dụ: tong_vien_phi([200, 150, 300]) -> 650; tong_vien_phi([]) -> 0.
    """
    # HOAN_THIEN (Câu 5a)
    if len(ds_phi) == 0:
        return 0
    return ds_phi[0] + tong_vien_phi(ds_phi[1:])


def la_doi_xung(ma):
    """Kiểm tra mã hồ sơ đọc xuôi và đọc ngược giống nhau."""
    # SUA_LOI (Câu 5b: chỉ sửa phần trường hợp cơ sở, giữ cách làm đệ quy)
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
