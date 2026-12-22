"""Câu 2 & Câu 6: Hàng đợi khám bệnh MediCare cài bằng danh sách liên kết đơn."""



class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self._size == 0

    def peek(self):
        """Có sẵn."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn."""
        kq = []
        cur = self.head
        while cur is not None:
            kq.append(cur.value)
            cur = cur.next
        return kq

    def enqueue(self, value):
        # HOAN_THIEN (Câu 2a: O(1))
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1
        return new_node

    def dequeue(self):
        # HOAN_THIEN (Câu 2b: O(1), rỗng báo IndexError("hàng đợi rỗng"), lấy cuối đặt tail = None)
        if self.head is None:
            raise IndexError("Hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        # HOAN_THIEN (Câu 2c: O(1))
        return self._size

    def huy_lich_kham(self, ma):
        # PHA_2 (Câu 6: xóa node đầu tiên có value == ma, cập nhật head/tail/_size, trả True/False)
        if self.head is None:
            return False

        # Trường hợp 2: Node cần xóa nằm ở ngay đầu (head)
        if self.head.value == ma:
            self.head = self.head.next
            # Nếu sau khi xóa, hàng đợi trở nên rỗng (tức ban đầu chỉ có 1 node)
            if self.head is None:
                self.tail = None
            self._size -= 1
            return True

        # Trường hợp 3: Node cần xóa nằm ở giữa hoặc cuối hàng đợi
        prev = self.head
        cur = self.head.next
        while cur is not None:
            if cur.value == ma:
                # Bỏ qua node cur
                prev.next = cur.next
                # Nếu node vừa xóa chính là tail (node cuối cùng)
                if cur == self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = cur
            cur = cur.next

        # Trường hợp 4: Duyệt hết danh sách nhưng không tìm thấy `ma`
        return False
