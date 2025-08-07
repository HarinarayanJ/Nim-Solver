l = list(map(int, input().split()))

x = 0
for i in l:
    x ^= i
if x == 0:
    print("Second")
else:
    print("First")

    xo = [x^i for i in l]

    if 0 in xo:
        print(xo.index(0) + 1)
    else:
        for i in range(len(l)):
            for j in range(l[i]):
                if xo[i] ^ j == 0:
                    print(i + 1, j)
                    break
