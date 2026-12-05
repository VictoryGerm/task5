from heap import BinaryHeap


def test_min_heap():
    heap = BinaryHeap(is_min=True)

    heap.push(5)
    heap.push(1)
    heap.push(3)

    assert heap.size() == 3
    assert heap.peek() == 1

    assert heap.pop() == 1
    assert heap.pop() == 3
    assert heap.pop() == 5
    assert heap.is_empty()


def test_max_heap():
    heap = BinaryHeap(is_min=False)

    heap.push(5)
    heap.push(1)
    heap.push(3)

    assert heap.peek() == 5

    assert heap.pop() == 5
    assert heap.pop() == 3
    assert heap.pop() == 1


def test_replace_top():
    heap = BinaryHeap(is_min=True)

    heap.push(10)
    heap.push(20)

    old = heap.replace_top(1)

    assert old == 10
    assert heap.peek() == 1


def test_heapify():
    heap = BinaryHeap(is_min=True)
    heap.heapify([4, 1, 3, 2])

    result = []

    while heap.size() > 0:
        result.append(heap.pop())

    assert result == [1, 2, 3, 4]


if __name__ == "__main__":
    test_min_heap()
    test_max_heap()
    test_replace_top()
    test_heapify()
    print("Тесты кучи пройдены")