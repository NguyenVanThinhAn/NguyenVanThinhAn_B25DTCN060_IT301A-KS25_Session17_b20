"""So sánh Insertion sort nối lại nút với cách chép ra list và dùng sorted()."""
import platform
import random
import sys
import timeit
from chuoi_don import OrderChain


def build_chain(pairs):
    chain = OrderChain()
    for code, minutes in pairs:
        chain.add(code, minutes)
    return chain


def sort_via_list(chain):
    """Chép toàn bộ nút ra list, gọi sorted() theo minutes rồi nối lại."""
    if chain.head is None or chain.head.next is None:
        return

    nodes = []
    cur = chain.head
    while cur is not None:
        nodes.append(cur)
        cur = cur.next

    nodes = sorted(nodes, key=lambda node: node.minutes)
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    nodes[-1].next = None
    chain.head = nodes[0]
    chain.tail = nodes[-1]


def measure(label, pairs, repeats=5):
    t_linked = timeit.timeit(
        lambda: build_chain(pairs).sort_by_time(),
        number=repeats,
    ) / repeats
    t_list = timeit.timeit(
        lambda: sort_via_list(build_chain(pairs)),
        number=repeats,
    ) / repeats
    c = build_chain(pairs)
    comps = c.sort_by_time()
    print(f"{label} (n={len(pairs)}):")
    print(f"  Insertion sort nối nút: {t_linked * 1000:.3f} ms | {comps} phép so sánh | bộ nhớ phụ O(1)")
    print(f"  Chép ra list + sorted : {t_list * 1000:.3f} ms | bộ nhớ phụ O(n)")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]} | {platform.system()} {platform.machine()} {platform.release()}")

    nearly_sorted = [(f"LZ{k:04d}", k) for k in range(3000)] + [("LZ9999", 1500)]
    measure("Gần xếp xong", nearly_sorted)

    rng = random.Random(20)
    shuffled = [(f"LZ{k:04d}", k) for k in range(3000)]
    rng.shuffle(shuffled)
    measure("Xáo trộn", shuffled)
