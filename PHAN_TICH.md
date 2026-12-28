# Phân tích và thiết kế: xếp chuỗi đơn chờ đóng gói

## 1. Input / Output của sort_by_time

- Đầu vào: đối tượng OrderChain hiện tại (gồm head, tail, size; mỗi Node có code, minutes, next). Không nhận tham số ngoài self.
- Đầu ra: sắp xếp lại chính các nút đang có theo minutes tăng dần (không tạo Node mới, không dùng list, sort(), sorted()), cập nhật đúng head, tail (tail.next là None), giữ nguyên size và trả về số phép so sánh (int).
- Trường hợp thường: chuỗi chưa xếp và có thể có nhiều đơn cùng phút; đơn cùng phút giữ nguyên thứ tự nhận trước -> đứng trước.
- Bẫy 1 (cùng thời gian hẹn): dùng so sánh >= khi nối cuối và < khi chèn đầu/giữa để nút đến sau không vượt lên trước nút cùng phút.
- Bẫy 2 (tail sau khi xếp): luôn cập nhật sorted_tail khi nối cuối và tách current.next = None trước khi chèn nên tail luôn trỏ đúng nút cuối và tail.next là None, không có vòng lặp hay nút treo.
- Bẫy 3 (không tạo nút mới): không cấp phát Node mới (kể cả dummy node); tập id(node) trước và sau khi xếp trùng nhau 100%.
- Bẫy 4 (chuỗi rỗng, một nút, đã xếp): rỗng trả 0 (head = tail = None); một nút trả 0 (tail is head); n nút đã xếp trả đúng n - 1.
- Bẫy 5 (3.001 nút gần xếp xong): 2.999 nút đầu nối thẳng qua sorted_tail trong O(1), chỉ nút cuối 1500 phải tìm chỗ chèn nên tổng cộng 4.502 phép so sánh (< 10.000) và chạy dưới 0,001 giây (< 0,5 giây).

## 2. Insertion sort trên danh sách liên kết: giải thuật từng bước và lưu đồ

Trên list, Insertion sort đi lùi từ cuối đoạn đã xếp về đầu để dịch các phần tử lớn hơn sang phải rồi đặt vào ô trống. Trên danh sách liên kết đơn không có con trỏ prev nên không đi lùi được; phần "dịch sang phải rồi đặt vào ô trống" được thay bằng tách nút current ra khỏi chuỗi chưa xếp, rồi tìm nút prev thích hợp từ đầu đoạn đã xếp và nối lại hai con trỏ (current.next = prev.next; prev.next = current) mà không cần dịch nút nào.

Giải thuật từng bước:
- B1: Nếu head is None hoặc head.next is None thì trả về 0.
- B2: Khởi tạo comparisons = 0, sorted_head = sorted_tail = head, current = head.next, đặt sorted_tail.next = None.
- B3: Khi current khác None: lưu next_node = current.next, tách current.next = None.
- B4: Tăng comparisons += 1. Nếu current.minutes >= sorted_tail.minutes thì nối thẳng cuối (sorted_tail.next = current; sorted_tail = current) rồi chuyển sang B7.
- B5: Tăng comparisons += 1. Nếu current.minutes < sorted_head.minutes thì chèn đầu (current.next = sorted_head; sorted_head = current) rồi chuyển sang B7.
- B6: Gán prev = sorted_head; lặp khi prev.next khác None: tăng comparisons += 1, nếu current.minutes < prev.next.minutes thì dừng; ngược lại prev = prev.next. Sau vòng lặp chèn current vào sau prev (current.next = prev.next; prev.next = current).
- B7: Gán current = next_node, quay lại B3.
- B8: Cập nhật self.head = sorted_head, self.tail = sorted_tail và trả về comparisons.

Lưu đồ:
Bắt đầu -> head rỗng hoặc 1 nút? -> (Có) trả về 0
  | (Không)
sorted_head = sorted_tail = head; current = head.next; sorted_tail.next = None
  v
Lặp khi current != None:
  tách current -> so sánh với sorted_tail
    -> Nếu >= sorted_tail: nối cuối, cập nhật sorted_tail
    -> Ngược lại, so sánh với sorted_head
       -> Nếu < sorted_head: chèn đầu, cập nhật sorted_head
       -> Ngược lại: đi từ sorted_head tìm prev, chèn sau prev
  current = next_node
  v
head = sorted_head; tail = sorted_tail -> Trả về comparisons

## 3. Đạt n − 1 phép so sánh với chuỗi đã xếp

Nếu mỗi lần chèn đều duyệt từ đầu chuỗi đã xếp (sorted_head) cho tới khi gặp nút lớn hơn, thì ở bước thứ i (đoạn đã xếp có i nút) chuỗi đã xếp phải đi qua toàn bộ i nút mới biết vị trí chèn là cuối cùng. Tổng số phép so sánh qua n - 1 bước là 1 + 2 + ... + (n - 1) = n(n - 1)/2.

Để đạt đúng n - 1 phép so sánh, ta giữ thêm con trỏ sorted_tail trỏ tới nút lớn nhất hiện có của đoạn đã xếp và luôn so sánh current.minutes >= sorted_tail.minutes trước tiên. Khi chuỗi đã xếp, mọi bước đều thỏa ngay ở phép so sánh đầu tiên và nối thẳng vào cuối trong O(1), nên tổng cộng đúng n - 1 phép so sánh.

## 4. Chạy tay ví dụ

Ví dụ: LZ101 (30), LZ102 (10), LZ103 (45), LZ104 (10), LZ105 (20).
Ban đầu: đoạn đã xếp là LZ101 (30).

| Nút lấy ra | Chuỗi đã xếp sau bước | Số phép so sánh |
|---|---|---|
| LZ102 (10) | LZ102 (10) -> LZ101 (30) | 2 (so tail 30: sai, so head 30: đúng -> chèn đầu) |
| LZ103 (45) | LZ102 (10) -> LZ101 (30) -> LZ103 (45) | 1 (so tail 30: đúng -> nối cuối) |
| LZ104 (10) | LZ102 (10) -> LZ104 (10) -> LZ101 (30) -> LZ103 (45) | 3 (so tail 45: sai, so head 10: sai, so nút kế 30: đúng -> chèn sau LZ102) |
| LZ105 (20) | LZ102 (10) -> LZ104 (10) -> LZ105 (20) -> LZ101 (30) -> LZ103 (45) | 4 (so tail 45: sai, so head 10: sai, so 10: sai, so 30: đúng -> chèn sau LZ104) |

Tổng số phép so sánh: 2 + 1 + 3 + 4 = 10 phép so sánh (khớp kết quả chạy thật).

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| LZ101(30), LZ102(10), LZ103(45), LZ104(10), LZ105(20) | LZ102 -> LZ104 -> LZ105 -> LZ101 -> LZ103, head=LZ102, tail=LZ103, giữ id nút | Khớp (10 phép so sánh, head=LZ102, tail=LZ103, tail.next=None, same_ids=True) |
| Chuỗi rỗng [] | 0 phép so sánh, head=None, tail=None | Khớp (0, head=None, tail=None) |
| Một nút [A(1)] | 0 phép so sánh, head is tail | Khớp (0, head=A, tail=A, tail.next=None) |
| Đã xếp 4 nút [A(1), B(2), C(3), D(4)] | 3 phép so sánh (n - 1), giữ nguyên thứ tự | Khớp (3 phép so sánh, A -> B -> C -> D) |
| Ngược thứ tự 3 nút [A(30), B(20), C(10)] | C(10) -> B(20) -> A(30), head=C, tail=A | Khớp (4 phép so sánh, head=C, tail=A, tail.next=None) |
| 3.000 nút 0..2999 + LZ9999(1500) ở cuối | Chèn đúng vị trí, < 0.5s, < 10.000 phép so sánh | Khớp (4.502 phép so sánh, ~0.665 ms, head=LZ0000, tail=LZ2999) |

## 6. Độ phức tạp

- Thời gian tốt nhất: O(n) khi chuỗi đã xếp tăng dần (chỉ tốn n - 1 phép so sánh và nối đuôi O(1) mỗi nút).
- Thời gian xấu nhất: O(n^2) khi chuỗi xếp ngược hoặc các nút mới luôn rơi về gần cuối đoạn đã xếp nhưng nhỏ hơn sorted_tail (như trường hợp nút nhỏ nằm xen kẽ).
- Bộ nhớ phụ: O(1) vì chỉ dùng vài biến con trỏ (sorted_head, sorted_tail, current, next_node, prev) và biến đếm comparisons, không tạo list hay Node mới.

## 7. Nghiên cứu mở rộng

Trong thực tế, thuật toán thường dùng nhất để sắp xếp danh sách liên kết là Merge Sort (sẽ học ở Session 17). Lý do các thuật toán cho danh sách liên kết tránh truy cập theo chỉ số là vì liên kết đơn không hỗ trợ O(1) random access như mảng; mỗi lần truy cập phần tử thứ i đều phải đi từ head mất O(i), nên nếu dùng Binary Insertion Sort hay QuickSort theo chỉ số thì độ phức tạp bị phình nặng. Merge Sort chỉ cần duyệt tuần tự bằng con trỏ nhanh/chậm để chia đôi và trộn hai nửa đã xếp trong O(n log n) thời gian, ổn định (stable) và rất hợp với cấu trúc nối con trỏ.

Kết quả đo bằng nghien_cuu.py (Python 3.15.3, macOS Darwin arm64 27.3.0, trung bình 5 lần chạy):

| Kịch bản | Insertion sort nối nút | Chép ra list + sorted() |
|---|---|---|
| Gần xếp xong (n = 3.001) | 0.665 ms (4.502 phép so sánh, bộ nhớ phụ O(1)) | 0.699 ms (bộ nhớ phụ O(n)) |
| Xáo trộn (n = 3.000) | 72.886 ms (2.233.836 phép so sánh, bộ nhớ phụ O(1)) | 0.984 ms (bộ nhớ phụ O(n)) |

Ước lượng bộ nhớ phụ:
- Insertion sort nối nút: O(1) (~vài tham chiếu, vài chục byte bất kể n).
- Chép ra list + sorted(): O(n) (một list 3.000 con trỏ ~24 KB ở 64-bit, cộng thêm bộ nhớ tạm của Timsort lên tới ~O(n)).

Kết luận gửi nhóm:
- Giữ cách nối lại nút (Insertion sort có sorted_tail) khi chuỗi gần như đã xếp xong, ràng buộc nghiêm ngặt không được cấp phát bộ nhớ phụ hoặc bắt buộc giữ nguyên object Node mà không tạo cấu trúc phụ.
- Chấp nhận chép ra list và dùng sorted() (hoặc nâng cấp sang Merge Sort trực tiếp trên danh sách liên kết) khi dữ liệu xáo trộn mạnh và kích thước lớn, vì ở 3.000 nút xáo trộn sorted() nhanh hơn khoảng 74 lần (0.984 ms so với 72.886 ms).

Nguồn đã đọc:
- GeeksforGeeks — Merge Sort for Linked Lists: https://www.geeksforgeeks.org/merge-sort-for-linked-list/
- Wikipedia — Merge sort (Linked lists): https://en.wikipedia.org/wiki/Merge_sort#Use_with_tape_drives
- Python Docs — Sorting HOW TO (Timsort stability & key): https://docs.python.org/3/howto/sorting.html
