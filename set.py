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

import os
while 5>1:
    print('hello')
To stop while command press ctrl+c

""" print('saurabh")= note/ comment
"""
import os
print(os.getcwd())
import os
os.rmdir("saurabh")
os.remove('saurabh.py')
os.system("color ac")


 # Union of two sets:   we can use . union or|
set1 = {"a", "b", "c"}
set2 ={1,2,3,4,"a","b"}

set3 = set1.union(set2)
print(set3)

# update two sets= we can easily join by using update .update changes the orignal  set ,does not create the  new  set
 
set1.update(set2)
print(set1)



# intersection write only common characters i.e duplicate
set3=set1.intersection(set2)
print(set3)

# we can use  &  operator , same result will apppear
set3= set1 & set2
print(set3)={'a', 'b'}
























































