from event_order import process_events


def test_simple_case():
    events = [
        {"id": 1, "time": 10},
        {"id": 2, "time": 7},
        {"id": 3, "time": 15},
    ]

    result = list(process_events(events, 5))

    expected = [
        {"id": 2, "time": 7},
        {"id": 1, "time": 10},
    ]

    assert result == expected


def test_empty_stream():
    events = []
    result = list(process_events(events, 0))

    assert result == []


def test_lag_zero():
    events = [
        {"id": 1, "time": 5},
        {"id": 2, "time": 5},
        {"id": 3, "time": 6},
    ]

    result = list(process_events(events, 0))

    expected = [
        {"id": 1, "time": 5},
        {"id": 2, "time": 5},
        {"id": 3, "time": 6},
    ]

    assert result == expected


def test_equal_times_keep_input_order():
    events = [
        {"id": 10, "time": 4},
        {"id": 20, "time": 4},
        {"id": 30, "time": 4},
    ]

    result = list(process_events(events, 1))

    expected = [
        {"id": 10, "time": 4},
        {"id": 20, "time": 4},
        {"id": 30, "time": 4},
    ]

    assert result == expected


def test_all_events_at_end():
    events = [
        {"id": 1, "time": 100},
        {"id": 2, "time": 101},
    ]

    result = list(process_events(events, 0))

    expected = [
        {"id": 1, "time": 100},
        {"id": 2, "time": 101},
    ]

    assert result == expected


if __name__ == "__main__":
    test_simple_case()
    test_empty_stream()
    test_lag_zero()
    test_equal_times_keep_input_order()
    test_all_events_at_end()
    print("Тесты варианта 5 пройдены")