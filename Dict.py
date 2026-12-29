# 01. Create a student dictionary with name, age, city and course. Print it. 
print("student- Q1")

print ("=============")

student = {
 "name" :"sidhu" ,
 "age" :30 , 
 "city" : "Bang",
 "course" : "DE"
 }

# print(student)

# 02. Read the city using square brackets and get(). 
print("student- Q2")
print ("=============")

print(student["city"])
print(student.get("city"))

# 03. Read a missing phone key using get() with a default value. 
print("student- Q3")
print ("=============")


phone = student.get("phone","NA")
print(phone)

print(student)

# 04. Update the age and add a phone number using assignment.
print("student- Q4")
print ("=============")

student["age"] = 45
student["phone"] = 8892187130
student.update({"email":"adb@gmail.com" , "ID" : 107})
print(student)

print("student- Q5")
print ("=============")

#  remove city key using pop() and print the value.
print("student- Q6")
print ("=============")

print(student.pop("city"))
print(student)

# 07. Delete a key using del. 
print("student- Q7")
print ("=============")

del student["email"]

print(student)

# 08. Remove the last inserted pair using popitem().

print("student- Q8")
print ("=============")
print(student.popitem())
print(student)

# 09. Clear a dictionary and check whether it is empty.
print("student- Q9")
print ("=============")
student.clear()
print(student)
print(bool(student))
if not student:
  print("Dictionary is empty")
else:
  print("Dictionary is not empty")

student = {
 "name" :"sidhu" ,
 "age" :30 , 
 "city" : "Bang",
 "course" : "DE"
 }
print("student- Q9")
print ("=============")

keyss = student.keys()
valuess = student.values()
itemss = student.items()
 
# print(f"keyss:{keyss}, valuess:{valuess}, itemss:{itemss}")

print ("=============")
print (keyss)
print ("=============")
print (valuess)
print ("=============") 
print (itemss)

# 11. Check whether a given key exists in a dictionary. 
print("student- Q11")
print ("=============")

key = "venkat"
# ls = [1,2,3]

# if 1 in ls :
# 	print ("1 is exist in list")
# else :
# 	print (" not in list ")


if key in student:
	print (" key is exists")
	
else:
	print ("sorry key not exists")

# 12. Read a name and integer age from user input and store them in a dictionary.

# print("student- Q12")
# print ("=============")
# # x = input("Enter name : ")

# print(type(x))

# y = int(input("Enter your age : "))

# dict = {
# "name" : x,
# "age" : y
# }

# print(dict)



freq = {}

for ch in "banana":
    freq[ch] = freq.get(ch,0) + 1

print(freq)

#  # 16. Find the most frequent character in "mississippi".
print("================================ q16")
word = "mississippi"
freq = {}

for char in word:
    freq[char] = freq.get(char, 0) + 1
print(freq)

top_2 = []

for i in range(2):
    key = max(freq, key=freq.get)
    top_2.append((key, freq[key]))
    del freq[key]

print(top_2)









# for character in word:
# 	if character in freq:
# 		freq[character]+=1
# 	else:
# 		freq[character]=1
# print(f"occurrences: {freq}")
# max_value=max(freq.values())
# max_key,max_value =max(freq.items())
# print(max_key,max_value)
