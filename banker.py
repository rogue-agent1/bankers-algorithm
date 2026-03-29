#!/usr/bin/env python3
"""Banker's algorithm — deadlock avoidance."""
import sys

def is_safe(available, maximum, allocation):
    n = len(maximum); m = len(available)
    need = [[maximum[i][j]-allocation[i][j] for j in range(m)] for i in range(n)]
    work = list(available); finish = [False]*n; seq = []
    while len(seq) < n:
        found = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                work = [work[j]+allocation[i][j] for j in range(m)]
                finish[i] = True; seq.append(i); found = True
        if not found: break
    return (all(finish), seq)

if __name__ == "__main__":
    available = [3, 3, 2]
    maximum = [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]]
    allocation = [[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]]
    safe, seq = is_safe(available, maximum, allocation)
    print(f"System is {'SAFE' if safe else 'UNSAFE'}")
    if safe: print(f"Safe sequence: {['P'+str(i) for i in seq]}")
    print(f"\nRequest: P1 asks for [1,0,2]")
    req = [1,0,2]
    new_avail = [available[j]-req[j] for j in range(3)]
    new_alloc = [row[:] for row in allocation]
    new_alloc[1] = [new_alloc[1][j]+req[j] for j in range(3)]
    safe2, seq2 = is_safe(new_avail, maximum, new_alloc)
    print(f"After granting: {'SAFE' if safe2 else 'UNSAFE'}")
    if safe2: print(f"Safe sequence: {['P'+str(i) for i in seq2]}")
