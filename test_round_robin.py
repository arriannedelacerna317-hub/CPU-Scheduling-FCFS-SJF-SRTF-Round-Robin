from types import SimpleNamespace

from round_robin import round_robin  # adjust to your module name


def make(pid, at, bt, order):
    return SimpleNamespace(pid=pid, at=at, bt=bt, order=order,
                           remaining=bt, start=None, ct=None)


def test_classic_example():
    procs = [make("P1", 0, 5, 0), make("P2", 1, 3, 1), make("P3", 2, 1, 2)]
    result = round_robin(procs, quantum=2)
    # adjust `.timeline` if your Result class names it differently
    assert result.timeline == [
        ("P1", 0, 2), ("P2", 2, 4), ("P3", 4, 5),
        ("P1", 5, 7), ("P2", 7, 8), ("P1", 8, 9),
    ]


def test_idle_gap():
    procs = [make("P1", 0, 2, 0), make("P2", 5, 1, 1)]
    result = round_robin(procs, quantum=2)
    assert ("IDLE", 2, 5) in [(str(p), s, e) for p, s, e in result.timeline] \
        or any(s == 2 and e == 5 for _, s, e in result.timeline)


def test_original_input_not_mutated():
    procs = [make("P1", 0, 3, 0)]
    round_robin(procs, quantum=2)
    assert procs[0].remaining == 3 and procs[0].ct is None
