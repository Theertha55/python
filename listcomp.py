l1 = [1,2,3,4,5]
l2 = [1,2,3,3,6]


if len(l1) == len(l2):
     print("same length")
else:
    print("different length")

s1 = 0
s2 = 0
for i in range(len(l1)):
    s1 = s1+l1[i]
print("the sum of list is:",s1)
for i in range(len(l2)):
    s2=s2+l2[i]
print("the sum of list is:",s2)
if s1 == s2:
   print("sum is same")
else:
    print("sum is different")

print("the common element in list is:")


for i in l1:
    if i in l2:
       print(i)