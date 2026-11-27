# what is tuple?
# tuple is variable that store multiple values.
# tuple_name = (value1,...,valueN)
# access by index,duplicate: ok
# change value: oknt'

date_of_births = ("13-08-2007","10-10-2000","11-11-2011","10-10-2000")

# date_of_births[0] = "..." # error

print(f"date_of_births.count(\"10-10-2000\") = {date_of_births.count("10-10-2000")}")
print(f"date_of_births.index(\"10-10-2000\") = {date_of_births.index("10-10-2000")}")
print(f"len(date_of_births) = {len(date_of_births)}") 
print(f"date_of_births = {date_of_births}")