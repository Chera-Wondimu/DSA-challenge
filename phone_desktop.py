t = int(input())
for _ in range(t):
    x, y = map(int, input().split())
    screens = (y + 1) // 2
    remaining = screens * 15 - y * 4
    extra = max(0, (x - remaining + 14) // 15)
    print(screens + extra)