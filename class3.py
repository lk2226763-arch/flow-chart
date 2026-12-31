"""number = int(input("Enter Number to Check: "))
print("Number to be checked:",number)

if number>0:
    print("This is a positive number ")

elif number<0:
    print("This is a negative number")

else:
    print("This is neutral")"""


"""number = int(input("Enter Number to check: "))
print("Number to be checked :",number)

if number%2==0 :
    print("This is an even number")

else:
    print("This an odd number")"""

lst = ['apple','Guava','mango','banana','kiwi']
print("length of list:", len(lst))
print("First element:", lst[0])
print("last element",lst[-1])

lst.append('papaya')
print("updated list :", lst)

lst.remove('Guava')
print("updated list :", lst)

lst.sort()
print("sorted list :", lst)

lst.pop(1)
print("updated list :", lst)

lst.reverse()
print("reversed list :", lst)

print("multiplication on list :", lst*2)

lst = lst[:4]
print("sliced list :", lst)

lst.clear()
print("updated list :", lst)






