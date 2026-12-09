import sys
import heapq

input = sys.stdin.readline

N, M = map(int, input().split())
problems = []

for _ in range(N):
    D, P, T, E = map(int, input().split())

    if E:
        D = (D + 1) // 2
        P //= 2

    if T:
        P = 0

    problems.append((D, P))

HD, HP = map(int, input().split())

problems.sort()

heap = []
idx = 0
answer = 0

for _ in range(M):
    while idx < N and problems[idx][0] <= HD:
        heapq.heappush(heap, problems[idx][1])
        idx += 1

    if not heap:
        print(-1)
        sys.exit()

    P = heapq.heappop(heap)

    answer += max(0, P - HP)

    HD += 1
    HP += 1

print(answer)