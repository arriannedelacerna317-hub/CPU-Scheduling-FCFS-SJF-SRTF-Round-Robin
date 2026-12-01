from copy import deepcopy

from fcfs import IDLE, Result


def sjf(procs):
    procs, timeline, time, finished = deepcopy(procs), [], 0, set()
    while len(finished) < len(procs):
        ready = [p for p in procs if p.at <= time and p.pid not in finished]
        if not ready:
            nxt = min(p.at for p in procs if p.pid not in finished)
            timeline.append((IDLE, time, nxt))
            time = nxt
            continue
        p = min(ready, key=lambda x: (x.bt, x.at, x.order))
        p.start = time
        timeline.append((p.pid, time, time + p.bt))
        time += p.bt
        p.ct = time
        finished.add(p.pid)
    return Result("SJF", "Shortest Job First (non-preemptive)", procs, timeline)
