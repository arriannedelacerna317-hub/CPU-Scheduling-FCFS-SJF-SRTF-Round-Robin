from copy import deepcopy

from fcfs import IDLE, Result


def srtf(procs):
    procs, timeline, time, done = deepcopy(procs), [], 0, 0
    current = None
    while done < len(procs):
        ready = [p for p in procs if p.at <= time and p.remaining > 0]
        if not ready:
            nxt = min(p.at for p in procs if p.remaining > 0)
            timeline.append((IDLE, time, nxt))
            time, current = nxt, None
            continue
        best = min(ready, key=lambda x: (x.remaining, x.at, x.order))
        if current in ready and current.remaining == best.remaining:
            best = current
        current = best
        if current.start is None:
            current.start = time
        timeline.append((current.pid, time, time + 1))
        current.remaining -= 1
        time += 1
        if current.remaining == 0:
            current.ct = time
            done += 1
    return Result("SRTF", "Shortest Remaining Time First (preemptive)", procs, timeline)
