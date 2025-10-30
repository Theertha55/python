N =  int(input("enter the number of terms"))
a,b = 0,1

for _ in range(N):
    print(a, end=' ')
    a, b = b, a + b