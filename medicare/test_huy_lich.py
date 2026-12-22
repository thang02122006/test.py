"""Câu 7: Kiểm thử phương thức huy_lich_kham với pytest."""
from hang_doi import LinkedQueue


def test_huy_lich_cuoi_hang():
    # PHA_2 (Câu 7a: xóa assert False và viết kiểm thử hủy cuối hàng rồi thêm mới)
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    assert q.huy_lich_kham("C") is True
    assert q.to_list() == ["A", "B"]
    assert q.size() == 2

    # Thêm mới sau khi hủy cuối hàng để đảm bảo con trỏ tail được cập nhật đúng
    q.enqueue("D")
    assert q.to_list() == ["A", "B", "D"]
    assert q.size() == 3


def test_huy_lich_dau_hang():
    # PHA_2 (Câu 7b: xóa assert False và viết kiểm thử hủy đầu hàng rồi dequeue)
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    assert q.huy_lich_kham("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2

    # Dequeue sau khi hủy đầu hàng để đảm bảo con trỏ head được cập nhật đúng
    assert q.dequeue() == "B"
    assert q.to_list() == ["C"]
    assert q.size() == 1
