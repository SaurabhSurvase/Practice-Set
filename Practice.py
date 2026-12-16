import datetime
curdate=datetime.datetime.now()
# print(curdate)
day=curdate.day
month=curdate.month
year=curdate.year
day=(day+1)
# month=month+1
if day >31 :
    day=day % 31
    month=month%12 +1
    year=year+1
else:
    if  month>12:
        month=month % 12
        year=year+1

print(year,month,day)


# To calculate Yesterday date 


import datetime
curdate=datetime.datetime.now()
# print(curdate)
day=curdate.day
month=curdate.month
year=curdate.year
day=(day-1)
# month=month+1
if day >31 :
    day=day % 31
    month=month%12 +1
    year=year+1
else:
    if  month>12:
        month=month % 12
        year=year+1

print(year,month,day)



import  datetime
curdate= datetime.datetime.now()
enddate=datetime.datetime(2026,12,31)
daydif=enddate-curdate
print(daydif)
day=curdate.day
month=curdate.month
year=curdate.year
# if day>31:
#     day=day % 31
#     month=month%12
   
#     year=year+1
day=day+1
print(day,month,year)

day=day-2
print(day,month,year)




import datetime
# currentdate=datetime.datetime.now()
# day=int(input("Enter date her:"))
# month=int(input('Enter your month here:'))
# Year=int(input("enter your year here:"))
# pastdate=print(Year,month,day)

curdate=datetime.datetime.now()
day=datetime.datetime(int(input("enter your year:")))
month=datetime.date(int(input("enter your month here:")))
year=datetime.datetime(int(input("enter your day here:")))


daydef=enddate-curdate
print(daydef)


def saurabh(age):
    if age >=25:
       print("Your age is greater than 25 and your present ahe is  ",age)
    else:
       print("Your age is less than 25 and your present age is ",age)   
saurabh(25)
saurabh(18)
saurabh(16)
saurabh(18)

def cel_to_ferheneit(celcius):
    return(celcius*9/5 +32)

print(cel_to_ferheneit(37))
print(cel_to_ferheneit(40))


def cel_to_ferheneit(celcius):
    return(celcius*9/5 +32)

print(cel_to_ferheneit(37))
print(cel_to_ferheneit(40))

"Python arguments"
def function(name="sagar",age=25):
    print("Your name is ",name,"and age is a", age)

function(27)
function("AMIT")
function()
function(24)


















