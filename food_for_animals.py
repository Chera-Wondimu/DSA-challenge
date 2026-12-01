t = int(input())
for _ in range(t):
    a, b, c, x, y = map(int, input().split())
    dog = max(0, x - a)
    cat = max(0, y - b)
    if dog + cat <= c:
        print("YES")
    else:
        print("NO")
