class BinaryHeap:
    def __init__(self, is_min=True):
        self.items = []
        self.is_min = is_min

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        if self.is_empty():
            raise IndexError("Куча пуста")
        return self.items[0]

    def push(self, value):
        self.items.append(value)
        self.__sift_up(len(self.items) - 1)

    def pop(self):
        if self.is_empty():
            raise IndexError("Куча пуста")

        top = self.items[0]
        last = self.items.pop()

        if len(self.items) > 0:
            self.items[0] = last
            self.__sift_down(0)

        return top

    def replace_top(self, value):
        if self.is_empty():
            raise IndexError("Куча пуста")

        old_top = self.items[0]
        self.items[0] = value
        self.__sift_down(0)
        return old_top

    def heapify(self, values):
        self.items = list(values)

        last_index = len(self.items) - 1
        start = (last_index - 1) // 2

        while start >= 0:
            self.__sift_down(start)
            start = start - 1

    def __has_priority(self, first, second):
        if self.is_min:
            return first < second
        else:
            return first > second

    def __sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.__has_priority(self.items[index], self.items[parent]):
                self.items[index], self.items[parent] = (
                    self.items[parent],
                    self.items[index],
                )
                index = parent
            else:
                break

    def __sift_down(self, index):
        size = len(self.items)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            best = index

            if left < size:
                if self.__has_priority(self.items[left], self.items[best]):
                    best = left

            if right < size:
                if self.__has_priority(self.items[right], self.items[best]):
                    best = right

            if best == index:
                break

            self.items[index], self.items[best] = (
                self.items[best],
                self.items[index],
            )
            index = best