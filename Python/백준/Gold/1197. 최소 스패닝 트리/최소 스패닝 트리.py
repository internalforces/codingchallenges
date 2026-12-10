
import sys
input = sys.stdin.readline

V, E = map(int, input().split())

parent = list(range(V + 1))
edges = []

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a, b):
    a = find(a)
    b = find(b)

    if a == b:
        return False

    if a < b:
        parent[b] = a
    else:
        parent[a] = b

    return True

for _ in range(E):
    a, b, c = map(int, input().split())
    edges.append((c, a, b))

edges.sort()

result = 0
count = 0

for c, a, b in edges:
    if union(a, b):
        result += c
        count += 1

        if count == V - 1:
            break

print(result)
