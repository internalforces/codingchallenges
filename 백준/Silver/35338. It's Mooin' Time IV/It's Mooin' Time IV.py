import sys


def solve():
    tokens = iter(sys.stdin.read().split())
    t = int(next(tokens))
    k = int(next(tokens))
    output = []

    for _ in range(t):
        n = int(next(tokens))
        s = next(tokens)
        output.append("YES")

        if k == 0:
            continue

        keys = ["M"] * n
        flipped = False

        for i in range(n - 1, -1, -1):
            if (s[i] == "O") ^ flipped:
                keys[i] = "O"
                flipped = not flipped

        output.append("".join(keys))

    sys.stdout.write("\n".join(output) + "\n")


if __name__ == "__main__":
    solve()