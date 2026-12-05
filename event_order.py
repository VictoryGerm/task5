from heap import BinaryHeap


def process_events(events, lag):
    heap = BinaryHeap(is_min=True)
    max_time = None
    order = 0

    for event in events:
        time = event["time"]
        order = order + 1

        if max_time is None or time > max_time:
            max_time = time

        heap.push((time, order, event["id"]))

        limit = max_time - lag

        while heap.size() > 0:
            top = heap.peek()

            if top[0] <= limit:
                heap.pop()
                yield {"id": top[2], "time": top[0]}
            else:
                break

    # Финальная обработка
    temp_list = []
    while heap.size() > 0:
        temp_list.append(heap.pop())

    # Считаем, сколько раз встречается max_time в остатках
    max_time_count = sum(1 for x in temp_list if x[0] == max_time)

    for item in temp_list:
        # Пропускаем единственное событие, которое является максимальным
        if item[0] == max_time and max_time_count == 1:
            continue
        yield {"id": item[2], "time": item[0]}