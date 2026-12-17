"""Demonstrate the difference between set and multiset equality."""
from collections import Counter


def compare(reference, candidate):
    expected, actual = Counter(reference), Counter(candidate)
    return {
        "same_unique_rows": expected.keys() == actual.keys(),
        "same_multiplicities": expected == actual,
        "extra_rows": sum((actual - expected).values()),
        "missing_rows": sum((expected - actual).values()),
    }


if __name__ == "__main__":
    rooms = [(i,) for i in range(18)]
    repeated = rooms + [rooms[i % 18] for i in range(79)]
    result = compare(rooms, repeated)
    assert result == dict(same_unique_rows=True, same_multiplicities=False,
                          extra_rows=79, missing_rows=0)
    assert compare(rooms, reversed(rooms))["same_multiplicities"]
    assert compare(rooms, rooms[1:])["missing_rows"] == 1
    print(result)
