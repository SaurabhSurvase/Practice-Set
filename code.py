list=['saurabh','ajay','sachin','dnyaneshwar','amruta']
list=['saurabh','ajay','sachin','dnyaneshwar','amruta']
print(list)
print(len(list))
print(list)
print(len(list))
print(list[3:])
if 'saurabh' in list:
    print("yes Saurabh im=n this list")
print(len(list))

update list:

list[0]='Nikita'
print(list)

list[1:2]=['Aditi','sanjay']
print(list)
list=['saurabh','ajay','sachin','dnyaneshwar','amruta']
print(list)
print(len(list))
print(list[3:])
if 'saurabh' in list:
    print("yes Saurabh im=n this list")
print(len(list))

update list:

list[0]='Nikita'
print(list)

list[1:2]=['Aditi','sanjay']
print(list)

insert into list:
print(len(list))
list.insert(0,"Pranali")
print(len(list))
print(list)

Add item in the List:

list.append('Nikita')
print(list)

list.insert(1,'Nikita')
print(list)

.Extend


fruits=["apple,", 'banana','cherry','orange','banana']
tuple=("apple,", 'banana','cherry','orange','banana')
list.extend(fruits)
print(list)

list.extend(tuple)
print(list)
list.extend(tuple)
print(list)


.Remove()
list.insert(1,'nikita')
list.remove('amruta')
print(list)

.pop()- Remove last name
.pop(1) -Remove index 1 
list.pop(1)
print(list)

=('saurabh','ajay', 'sujeet','sanjay','sahil','shubham','Mayur')
# print(type(tuple))
# print(tuple)
x=list(Y)
x.insert(5,'Nikita')
# print(x)
Y=tuple(x)
print(Y)



Y=('saurabh','ajay', 'sujeet','sanjay','sahil','shubham','Mayur')
# print(type(tuple))
# print(tuple)
x=list(Y)
x.insert(5,'Nikita')
# # print(x)
# Y=tuple(x)
# print(Y)
x.append("sasane")
Y=tuple(x)
# print(Y)
s=("Ranjana",)


x=list(Y)
x.pop(5)
Y=tuple(x)
print(Y)


Y += s
print(Y)


# import datetime
# x=datetime.datetime.now()
# # print(x)

# print(x.year)
# print(x.month)
# print(x.day)
# print((x.year),(x.strftime("%A")))
# s=datetime.datetime(2026,10,11)
# print(s.strftime('%A'))

# A=datetime.datetime(2018,6,1)
# print(A.strftime("%A"))

# x= datetime.datetime(2026,12,10)

# print(x)

# x=datetime.datetime(1999,10,11)
# print(x.strftime("%V"))

# x=datetime.datetime.now()
# print(x.strftime("%Y"))



import datetime
x=datetime.datetime.now()
print(x)

import datetime
y = int(input("Enter year: ")) 
m = int(input("Enter month: "))
d =int(input("Enter day: "))

dt = datetime.datetime(y,m,d)
print("Attendence date:")
print(dt.strftime("%d"),dt.strftime("%b"), dt.strftime("%Y"))

import datetime
y = int(input("Enter exam year: ")) 
m = int(input("Enter exam month: "))
d =int(input("Enter exam day: "))
dt = datetime.datetime(y,m,d)
cd = datetime.datetime.now()
dif = dt-cd
print(dif)

import datetime
y = int(input("Enter exam year: ")) 
m = int(input("Enter exam month: "))
d =int(input("Enter exam day: "))
dt = datetime.datetime(y,m,d)
dif = dt + datetime.timedelta(days=5)
print(dif)



































































































