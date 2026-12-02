t = int(input())
for _ in range(t):
    s = input()
    if '1' not in s:
        print(0)
    else:
        chera = s.index('1')
        lidia = s.rindex('1')
        print(s[chera:lidia + 1].count('0'))