"""Câu 8a: Kiểm chứng 4 trường hợp biên của huy_lich_kham (KHÔNG SỬA FILE NÀY)."""
from hang_doi import LinkedQueue


def in_trang_thai(q):
    return (
        f"to_list() = {q.to_list()}; size() = {q.size()}; "
        f"head is None: {q.head is None}; tail is None: {q.tail is None}"
    )


def chay():
    print("TH1. Hàng đợi rỗng, gọi huy_lich_kham('MC001')")
    q1 = LinkedQueue()
    kq1 = q1.huy_lich_kham("MC001")
    print(f"   huy_lich_kham trả {kq1}; {in_trang_thai(q1)}")

    print("TH2. Hàng đợi chỉ có MC001, hủy MC001")
    q2 = LinkedQueue()
    q2.enqueue("MC001")
    kq2 = q2.huy_lich_kham("MC001")
    print(f"   huy_lich_kham trả {kq2}; {in_trang_thai(q2)}")

    print("TH3. Hàng MC001, MC002, MC003; hủy phần tử cuối rồi thêm MC004")
    q3 = LinkedQueue()
    for ma in ("MC001", "MC002", "MC003"):
        q3.enqueue(ma)
    kq3 = q3.huy_lich_kham("MC003")
    print(f"   huy_lich_kham trả {kq3}; {in_trang_thai(q3)}")
    q3.enqueue("MC004")
    print(f"   Sau khi thêm MC004: {in_trang_thai(q3)}")

    print("TH4. Hàng MC001, MC002; gọi huy_lich_kham('MC999') (không có trong hàng)")
    q4 = LinkedQueue()
    q4.enqueue("MC001")
    q4.enqueue("MC002")
    kq4 = q4.huy_lich_kham("MC999")
    print(f"   huy_lich_kham trả {kq4}; {in_trang_thai(q4)}")


if __name__ == "__main__":
    chay()
