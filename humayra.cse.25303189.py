print (f"Name:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"Section:E")


arr = [10, 20, 30, 40, 50]
capacity = 10

# 1. Insertion: Insert 25 at position 3
arr.insert(2, 25)
print("After insertion:", arr)

# 2. Access: Display element at position 5
print("Element at position 5:", arr[4])

# 3. Removal: Remove element from position 2
arr.pop(1)
print("After removal:", arr)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")


arr = [15, 25, 35, 45, 55]
capacity = 5

# 1. Insertion: Insert 30 at position 3
if len(arr) == capacity:
    capacity = capacity * 2

arr.insert(2, 30)
print("After insertion:", arr)
print("New capacity:", capacity)

# 2. Access: Display element at position 4
print("Element at position 4:", arr[3])

# 3. Removal: Remove element from position 2
arr.pop(1)
print("After removal:", arr)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")

list=[5,3,9,8,2]
del list[2]
print (list)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")

list=[10,20,30,40]
list.remove(20)
print (list)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")

list=[1,2,3,4,5]
list.pop(4)
print(list)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")

list=[100,90,80,70,60]
list.clear()
print (list)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")

listA=[5,3,9,8,2]
listB=[1,7,4]
listA.append(listB)
print (listA)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")

listA=[5,3,9,8,2]
listB=[1,7,4]
listA.extend(listB)
print (listA)


print (f"NAME:Humayra Sanjida Hossain Tisha")
print (f"ID:25303189")
print (f"SECTION:E")

listA=[5,3,9,8,2]
listA.insert(2,4)
print (listA)