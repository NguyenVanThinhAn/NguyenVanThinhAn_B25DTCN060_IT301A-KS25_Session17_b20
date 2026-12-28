"""Xếp chuỗi đơn chờ đóng gói (danh sách liên kết đơn) theo thời gian hẹn của kho Lazada."""


class Node:
    def __init__(self, code, minutes):
        self.code = code
        self.minutes = minutes
        self.next = None


class OrderChain:
    def __init__(self):
        # Có sẵn: đầu, cuối, số nút của danh sách liên kết đơn (Session 07).
        self.head = None
        self.tail = None
        self.size = 0

    def add(self, code, minutes):
        """Có sẵn. Thêm một đơn vào cuối chuỗi, O(1)."""
        node = Node(code, minutes)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def lines(self):
        """Có sẵn. Các dòng "LZ101 (30 phút)" theo thứ tự chuỗi."""
        out, cur = [], self.head
        while cur is not None:
            out.append("%s (%d phút)" % (cur.code, cur.minutes))
            cur = cur.next
        return out

    def sort_by_time(self):
        """Xếp lại chuỗi theo phút tăng dần bằng cách nối lại các nút (không tạo nút mới, không dùng list); cùng phút giữ thứ tự cũ; trả về số phép so sánh."""
        # Ý tưởng: Insertion sort trực tiếp trên danh sách liên kết đơn, giữ con trỏ sorted_head và sorted_tail của đoạn đã xếp.
        # So sánh với sorted_tail trước để chuỗi đã xếp chỉ tốn n - 1 phép so sánh và nối thẳng O(1).
        # Độ phức tạp: thời gian tốt nhất O(n), xấu nhất O(n^2); bộ nhớ phụ O(1).
        if self.head is None or self.head.next is None:
            return 0

        comparisons = 0
        sorted_head = self.head
        sorted_tail = self.head
        current = self.head.next
        # Tách đoạn đã xếp khỏi phần còn lại để tránh vòng lặp khi nối lại con trỏ.
        sorted_tail.next = None

        while current is not None:
            next_node = current.next
            current.next = None

            # Nếu current >= sorted_tail thì giữ nguyên thứ tự cũ (ổn định) và nối thẳng vào cuối.
            comparisons += 1
            if current.minutes >= sorted_tail.minutes:
                sorted_tail.next = current
                sorted_tail = current
            else:
                # Nếu nhỏ hơn cả đầu chuỗi thì chèn vào đầu, dùng < để không vượt qua nút cùng phút.
                comparisons += 1
                if current.minutes < sorted_head.minutes:
                    current.next = sorted_head
                    sorted_head = current
                else:
                    # Đi từ đầu đoạn đã xếp tới nút cuối cùng có minutes <= current.minutes rồi chèn sau prev.
                    prev = sorted_head
                    while prev.next is not None:
                        comparisons += 1
                        if current.minutes < prev.next.minutes:
                            break
                        prev = prev.next
                    current.next = prev.next
                    prev.next = current

            current = next_node

        self.head = sorted_head
        self.tail = sorted_tail
        return comparisons


if __name__ == "__main__":
    chain = OrderChain()
    for code, minutes in (("LZ101", 30), ("LZ102", 10), ("LZ103", 45), ("LZ104", 10), ("LZ105", 20)):
        chain.add(code, minutes)
    chain.sort_by_time()
    print(" -> ".join(chain.lines()))
    chain.add("LZ106", 5)
    print("Thêm LZ106 sau khi xếp:", chain.lines()[-1], "| số đơn:", chain.size)
    chain.sort_by_time()
    print("Xếp lại:", chain.lines()[0], "| cuối:", chain.tail.code)
    empty = OrderChain()
    print("Chuỗi rỗng:", empty.sort_by_time(), empty.lines(), empty.tail)
    done = OrderChain()
    for k in range(1, 6):
        done.add("LZ20%d" % k, 10 * k)
    print("Chuỗi 5 đơn đã xếp:", done.sort_by_time(), "phép so sánh")
