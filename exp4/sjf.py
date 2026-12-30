# Shortest Job First Scheduling

processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

time = 0
completion = {}
pending = processes.copy()

while pending:
    ready = []

    for p in pending:
        if p[1] <= time:
            ready.append(p)

    if not ready:
        time += 1
        continue

    p = min(ready, key=lambda p: (p[2], p[1]))

    time += p[2]
    completion[p[0]] = time
    pending.remove(p)

print("SJF Scheduling")
print("PID\tAT\tBT\tCT\tWT\tTAT")

total_wt = 0
total_tat = 0

for p in processes:
    pid, at, bt = p

    ct = completion[pid]
    tat = ct - at
    wt = tat - bt

    total_wt += wt
    total_tat += tat

    print(pid, at, bt, ct, wt, tat, sep="\t")

n = len(processes)

print("Average WT:", total_wt / n)
print("Average TAT:", total_tat / n)