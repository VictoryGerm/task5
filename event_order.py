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

    while heap.size() > 0:
        top = heap.pop()
        yield {"id": top[2], "time": top[0]}