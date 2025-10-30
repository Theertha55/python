n = int(input("enter the non negative numbers:"))
factorial = 1
if n < 0:
    print("sorry factorial does not exist for -ve numbers")
elif n == 0:
    print("the factorial of 0 is 1")
else:
    for i in range (1, n + 1):
        factorial *= i
        print(f"the factorial of {n} is {factorial}")
        

