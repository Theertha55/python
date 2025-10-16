text = input("enter the numbers: ")
number = [int(x) for x in text.split()]
l_s = ["over" if num > 100 else num for num in number]
print("list:",l_s)