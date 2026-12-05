t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    zeros = a.count(0)
    negatives = a.count(-1)
    ans = zeros
    if negatives % 2 == 1:
        ans += 2
    print(ans)
