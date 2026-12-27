"""Day 27: activity selection (greedy).

Given activities with start and finish times, pick the largest set of
mutually compatible activities (no overlaps; one may start exactly when
another finishes). The greedy choice that works: always take the
compatible activity that finishes earliest, leaving maximal room for
the rest. Sorting by finish time gives an O(n log n) algorithm.
"""


def select_activities(activities):
    """Return indices (into the original list) of a max-size compatible set.

    Each activity is a (start, finish) pair with start <= finish.
    """
    for start, finish in activities:
        if start > finish:
            raise ValueError("activity start must not exceed its finish")
    order = sorted(range(len(activities)), key=lambda i: activities[i][1])
    chosen = []
    last_finish = None
    for i in order:
        start, finish = activities[i]
        if last_finish is None or start >= last_finish:
            chosen.append(i)
            last_finish = finish
    return chosen


if __name__ == "__main__":
    activities = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9),
                  (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]
    chosen = select_activities(activities)
    print(f"chosen activities: {chosen}")
    print([activities[i] for i in chosen])

    assert chosen == [0, 3, 7, 10]
    assert select_activities([]) == []
    assert select_activities([(2, 3)]) == [0]
    # Touching intervals are compatible.
    assert select_activities([(0, 1), (1, 2), (2, 3)]) == [0, 1, 2]
    # Earliest finish beats earliest start.
    assert select_activities([(0, 10), (1, 2), (2, 3), (3, 4)]) == [1, 2, 3]
    print("all tests passed")
