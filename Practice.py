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































