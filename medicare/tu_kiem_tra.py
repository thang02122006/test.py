"""Tự kiểm tra chặt toàn bộ Pha 1 (bao gồm cả thông báo IndexError và biên Undo/Redo)."""
from hang_doi import LinkedQueue
from quan_ly_ho_so import QuanLyHoSo
from de_quy import tong_vien_phi, la_doi_xung


def kiem_tra():
    # Kiểm tra LinkedQueue (Câu 2)
    q = LinkedQueue()
    bao_loi = False
    try:
        q.dequeue()
    except IndexError as err:
        bao_loi = (str(err) == "hàng đợi rỗng")
    assert bao_loi, 'Hàng rỗng phải báo IndexError("hàng đợi rỗng")'

    q.enqueue("MC001")
    q.enqueue("MC002")
    assert q.size() == 2, "Lỗi size() sau enqueue"
    assert q.dequeue() == "MC001", "Lỗi dequeue()"
    assert q.dequeue() == "MC002", "Lỗi dequeue() phần tử cuối"
    assert q.head is None and q.tail is None and q.size() == 0, "Lỗi head/tail sau khi rỗng"

    # Kiểm tra QuanLyHoSo (Câu 3 & 4)
    ql = QuanLyHoSo()
    assert ql.hoan_tac() is None and ql.lam_lai() is None
    assert ql.xoa_ho_so("MC999") is False
    assert ql.them_ho_so("MC001") is True
    assert ql.them_ho_so("MC002") is True
    assert ql.them_ho_so("MC003") is True
    assert ql.xoa_ho_so("MC002") is True and ql.ds_ho_so == ["MC001", "MC003"]
    assert ql.hoan_tac() == "MC002" and ql.ds_ho_so == ["MC001", "MC002", "MC003"]
    assert ql.lam_lai() == "MC002" and ql.ds_ho_so == ["MC001", "MC003"]
    assert ql.hoan_tac() == "MC002"
    ql.them_ho_so("MC004")
    assert ql.lam_lai() is None, "Thao tác mới phải xóa lịch sử làm lại"

    # Kiểm tra đệ quy (Câu 5)
    assert tong_vien_phi([200, 150, 300]) == 650, "Lỗi tong_vien_phi()"
    assert tong_vien_phi([]) == 0, "Lỗi tong_vien_phi([])"
    assert la_doi_xung("ABBA") is True, "Lỗi la_doi_xung độ dài chẵn"
    assert la_doi_xung("ABA") is True, "Lỗi la_doi_xung độ dài lẻ"
    assert la_doi_xung("") is True, "Lỗi la_doi_xung chuỗi rỗng"
    assert la_doi_xung("ABCD") is False, "Lỗi la_doi_xung không đối xứng"

    print("ĐẠT 100% TẤT CẢ KIỂM TRA PHA 1!")


if __name__ == "__main__":
    kiem_tra()
