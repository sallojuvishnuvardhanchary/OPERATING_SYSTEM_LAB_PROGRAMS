# FCFS Scheduling

processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

time = 0
total_wt = 0
total_tat = 0

print("FCFS Scheduling")
print("PID\tAT\tBT\tCT\tWT\tTAT")

for p in sorted(processes, key=lambda p: p[1]):
    pid, at, bt = p

    time = max(time, at)
    time += bt

    ct = time
    tat = ct - at
    wt = tat - bt

    total_wt += wt
    total_tat += tat

    print(pid, at, bt, ct, wt, tat, sep="\t")

n = len(processes)

print("Average WT:", total_wt / n)
print("Average TAT:", total_tat / n)