from copy import deepcopy

IDLE = "IDLE"


class Process:
    def __init__(self, pid, at, bt, order):
        self.pid, self.at, self.bt, self.order = pid, at, bt, order
        self.remaining = bt
        self.start = None
        self.ct = 0

    @property
    def tat(self):
        return self.ct - self.at

    @property
    def wt(self):
        return self.tat - self.bt

    @property
    def rt(self):
        return self.start - self.at


def merge_segments(segments):
    merged = []
    for pid, s, e in segments:
        if merged and merged[-1][0] == pid and merged[-1][2] == s:
            merged[-1] = (pid, merged[-1][1], e)
        else:
            merged.append((pid, s, e))
    return merged


class Result:
    def __init__(self, key, name, procs, timeline, rr_log=None, quantum=None):
        self.key, self.name = key, name
        self.procs = sorted(procs, key=lambda p: p.order)
        self.gantt = timeline if rr_log is not None else merge_segments(timeline)
        self.end_time = timeline[-1][2]
        self.rr_log, self.quantum = rr_log, quantum

    def avg(self, attr):
        return sum(getattr(p, attr) for p in self.procs) / len(self.procs)


def fcfs(procs):
    procs, timeline, time = deepcopy(procs), [], 0
    for p in sorted(procs, key=lambda x: (x.at, x.order)):
        if time < p.at:
            timeline.append((IDLE, time, p.at))
            time = p.at
        p.start = time
        timeline.append((p.pid, time, time + p.bt))
        time += p.bt
        p.ct = time
    return Result("FCFS", "First Come First Served", procs, timeline)
