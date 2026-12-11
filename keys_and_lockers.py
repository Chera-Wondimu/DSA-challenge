t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    ans = float('inf')
    for x in a:
        if x % 3 != 2:
            ans = min(ans, x)
    if ans != float('inf'):
        print(ans)
    else:
        print(-1)