import json
import sys

from event_order import process_events


def read_events(lines):
    events = []

    for line in lines:
        line = line.strip()

        if line != "":
            events.append(json.loads(line))

    return events


def main():
    if len(sys.argv) != 2:
        print("Использование: python main.py LAG")
        sys.exit(1)

    lag = int(sys.argv[1])
    events = read_events(sys.stdin)

    with sys.stdout as output:
        for event in process_events(events, lag):
            output.write(json.dumps(event))
            output.write("\n")


if __name__ == "__main__":
    main()