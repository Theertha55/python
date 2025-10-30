for n in range(1000, 10000):
    s = str(n)
    if s[0] in '02468' and s[1] in '02468' and s[2] in '02468' and s[3] in '02468':
        i = 1
        while i * i < n:
            i += 1
        if i * i == n:
            print(n)