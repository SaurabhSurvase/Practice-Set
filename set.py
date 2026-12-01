create a set 
myset={1,2,3,4,5,6,7,8,9,10}
print(myset)
print(len(myset))
print(type(myset))
thisset=set((1,2,3,4,5,6,7,8,9,11,12,13,'SAURABH','AJAY'))
for x in thisset:
    print(x)

Add item to set:-
myset.add(14)
print(myset)

add set to set:- " update()"

myset.update (thisset)
print(myset)

LIST=['CUT','paste','delete']
myset.update(LIST)
print(myset)


ADDITION OF TWO SETS
saurabh = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

saurabh.update(tropical)

print(saurabh)


REMOVE SET ITEMS:-(.remove)
myset.remove(1)
print(myset)={2, 3, 4, 5, 6, 7, 8, 9, 10}

myset.discard(4)
print(myset)={1, 2, 3, 5, 6, 7, 8, 9, 10}

myset={1,2,3,4,5,6,7,8,9,10}
x=myset.pop()
print(x)
print(myset)


thisset = {"apple", "banana", "cherry"}

thisset.clear()

print(thisset)


thisset = {"apple", "banana", "cherry"}

del thisset


























































