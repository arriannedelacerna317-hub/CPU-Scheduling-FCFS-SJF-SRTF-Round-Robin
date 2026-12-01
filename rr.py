from collections import deque
from copy import deepcopy

from fcfs import IDLE, Result


def round_robin(procs, quantum):
    procs = deepcopy(procs)
    ordered = sorted(procs, key=lambda x: (x.at, x.order))
    queue, timeline, log = deque(), [], []
    time, i, done, n = 0, 0, 0, len(procs)

    def admit(t):
        nonlocal i
        while i < n and ordered[i].at <= t:
            queue.append(ordered[i])
            i += 1

    admit(0)
    while done < n:
        if not queue:
            nxt = ordered[i].at
            timeline.append((IDLE, time, nxt))
            time = nxt
            admit(time)
            continue
        p = queue.popleft()
        if p.start is None:
            p.start = time
        run, before, t0 = min(quantum, p.remaining), p.remaining, time
        time += run
        p.remaining -= run
        timeline.append((p.pid, t0, time))
        admit(time)
        if p.remaining > 0:
            queue.append(p)
            status = "Requeued"
        else:
            p.ct, status = time, "Finished"
            done += 1
        log.append({"pid": p.pid, "start": t0, "end": time, "before": before,
                    "after": p.remaining, "status": status,
                    "queue": [q.pid for q in queue]})
    return Result("RR", f"Round Robin (time quantum = {quantum})", procs,
                  timeline, rr_log=log, quantum=quantum)
