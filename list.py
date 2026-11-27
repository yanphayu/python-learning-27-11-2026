# what is list?
# list: is variable that can store multiple value.
# list_name = [value1,value2,...,valueN]
# access by index,change value,duplicate: ok

foods = ["pizza", "bugar", "rice", "donut"]

# List Methods
# Method	            Description
# append(item)	        Add item at the end
# insert(index, item)	Insert item at specific index
# extend(iterable)	    Add multiple elements
# remove(item)	        Remove first matching item
# pop(index=-1)	        Remove and return item
# clear()	            Remove all elements
# index(item,start,end)	Find item index
# count(item)       	Count occurrences
# reverse()	            Reverse element order
# copy()	            Create a shallow copy
# sort(key=None, reverse=False)	Sort elements

foods.append("rice")
foods.insert(1, "chicken")
foods.extend(["potato", "bay srob"])
foods.remove("bay srob")
foods.pop(-1)  # remove and return that item
# foods.clear()
# print(foods.index("rice"))
# print(foods.count("rice"))
foods.reverse()

# new_foods_without_copy = foods
# new_foods_without_copy[0] = "soup" # foods also change
# print(new_foods_without_copy)

# new_foos_with_copy = foods.copy()
# new_foos_with_copy[0] = "soup" # foods no change
# print(new_foos_with_copy)
foods.sort()

print(foods)


# Built-in Functions
# Function	    Description
# len(iterable)	                        Return number of elements
# sum(iterable, start=0)	            Return sum
# min(iterable, key=None, default=...)	Return smallest item
# max(iterable, key=None, default=...)	Return largest item
# sorted(iterable, key=None, reverse=False)	Return new sorted list
# any(iterable)	Check if any element is True
# all(iterable)	Check if all elements are True
# enumerate(iterable, start=0)	Return index and value
# reversed(sequence)	Return reverse iterator
# list(iterable)	Create or convert to list

# print(foods)

# print(foods[0])
# print(foods[1])
# print(foods[2])

# print(foods[-1])
# print(foods[-2])
# print(foods[-3])

# for food in foods:
#     print(food,end=" ")

# print()

# for i in range(len(foods)):
#     print(f"food[{i}] = {foods[i]}")

# # Syntax	            អត្ថន័យ
# # list_name[index]	    យកធាតុមួយ
# # list_name[-index]	    យកធាតុពីខាងចុង
# # list_name[start:stop]	កាត់យកធាតុ
# # list_name[:stop]	    ចាប់ពីដើម
# # list_name[start:]	    រហូតដល់ចុង
# # list_name[:]	        Copy ទាំងអស់
# # list_name[::step]	    រំលងតាមចំនួនកំណត់
# # list_name[::-1]	    បញ្ច្រាសលំដាប់
# print("-"*20)
# print(f"foods[1] = {foods[1]}")
# print(f"foods[-2] = {foods[-2]}")
# print(f"foods[1:3] = {foods[1:3]}")
# print(f"foods[:2] = {foods[:2]}")
# print(f"foods[1:] = {foods[1:]}")
# print(f"foods[:] = {foods[:]}")
# print(f"foods[::2] = {foods[::2]}")
# print(f"foods[::-1] = {foods[::-1]}")
