#  Dictionary Methods in Python
# 1. get()
d = {"name": "Ravi", "age": 25}
print(d.get("name"))
# Output: Ravi

# 2. pop()
d = {"a": 10, "b": 20}
print(d.pop("a"))
print(d)
# Output: 10
# {'b': 20}

# 3. popitem()
d = {"a": 10, "b": 20}
print(d.popitem())
print(d)
# Output: ('b', 20)

# 4. keys()
d = {"a": 10, "b": 20}
print(d.keys())
# Output: dict_keys(['a', 'b'])

# 5. values()
d = {"a": 10, "b": 20}
print(d.values())
# Output: dict_values([10, 20])

# 6. items()
d = {"a": 10, "b": 20}
print(d.items())
# Output: dict_items([('a', 10), ('b', 20)])

# 7. clear()
d = {"a": 10}
d.clear()
print(d)
# Output: {}

# 8. update()
d = {"a": 10}
d.update({"b": 20})
print(d)
# Output: {'a': 10, 'b': 20}

# 9. setdefault()
d = {"a": 10}
print(d.setdefault("b", 20))
print(d)
# Output: 20
# {'a': 10, 'b': 20}

# 10. fromkeys()
d = dict.fromkeys(["a", "b"], 0)
print(d)
# Output: {'a': 0, 'b': 0}

# 11. copy()
d = {"a": 10}
x = d.copy()
print(x)
# Output: {'a': 10}

# list methods

# 1. append()
a = [10, 20]
a.append(30)
print(a)
# [10, 20, 30]

# 2. pop()
a = [10, 20, 30]
print(a.pop())
# 30

# 3. remove()
a = [10, 20, 30]
a.remove(20)
print(a)
# [10, 30]

# 4. clear()
a = [10, 20]
a.clear()
print(a)
# []

# 5. copy()
a = [10, 20]
b = a.copy()
print(b)
# [10, 20]

# 6. count()
a = [10, 20, 10, 30]
print(a.count(10))
# 2

# 7. reverse()
a = [10, 20, 30]
a.reverse()
print(a)
# [30, 20, 10]

# 8. insert()
a = [10, 30]
a.insert(1, 20)
print(a)
# [10, 20, 30]

# 9. extend()
a = [10, 20]
a.extend([30, 40])
print(a)
# [10, 20, 30, 40]

# 10. index()
a = [10, 20, 30]
print(a.index(20))
# 1

# 11. sort()
a = [30, 10, 20]
a.sort()
print(a)
# [10, 20, 30]

#  Tupple methods

# 1. count()
t = (10, 20, 10, 30)
print(t.count(10))
# Output: 2

# 2. index()
t = (10, 20, 30)
print(t.index(20))
# Output: 1


#  Set methods

# 1. copy()
a = {1, 2, 3}
b = a.copy()
print(b)
# {1, 2, 3}

# 2. clear()
a = {1, 2, 3}
a.clear()
print(a)
# set()

# 3. update()
a = {1, 2}
a.update({3, 4})
print(a)
# {1, 2, 3, 4}

# 4. add()
a = {1, 2}
a.add(3)
print(a)
# {1, 2, 3}

# 5. remove()
a = {1, 2, 3}
a.remove(2)
print(a)
# {1, 3}

# 6. pop()
a = {10}
print(a.pop())
# 10

# 7. union()
a = {1, 2}
b = {2, 3}
print(a.union(b))
# {1, 2, 3}

# 8. intersection()
a = {1, 2, 3}
b = {2, 3, 4}
print(a.intersection(b))
# {2, 3}

# 9. difference()
a = {1, 2, 3}
b = {2, 3, 4}
print(a.difference(b))
# {1}

# 10. issubset()
a = {1, 2}
b = {1, 2, 3}
print(a.issubset(b))
# True

# 11. issuperset()
a = {1, 2, 3}
b = {1, 2}
print(a.issuperset(b))
# True

# 12. isdisjoint()
a = {1, 2}
b = {3, 4}
print(a.isdisjoint(b))
# True

# 13. discard()
a = {1, 2, 3}
a.discard(2)
print(a)
# {1, 3}

# 14. difference_update()
a = {1, 2, 3}
a.difference_update({2, 3})
print(a)
# {1}

# 15. symmetric_difference()
a = {1, 2, 3}
b = {2, 3, 4}
print(a.symmetric_difference(b))
# {1, 4}

# 16. intersection_update()
a = {1, 2, 3}
a.intersection_update({2, 3, 4})
print(a)
# {2, 3}

# 17. symmetric_difference_update()
a = {1, 2, 3}
a.symmetric_difference_update({2, 3, 4})
print(a)
# {1, 4}


#  String methods

# 1. lower()
print("HELLO".lower())
# hello

# 2. upper()
print("hello".upper())
# HELLO

# 3. title()
print("hello python".title())
# Hello Python

# 4. capitalize()
print("hello PYTHON".capitalize())
# Hello python

# 5. split()
print("a b c".split())
# ['a', 'b', 'c']

# 6. rsplit()
print("a-b-c".rsplit("-", 1))
# ['a-b', 'c']

# 7. splitlines()
print("hello\npython".splitlines())
# ['hello', 'python']

# 8. strip()
print("  hello  ".strip())
# hello

# 9. rstrip()
print("hello  ".rstrip())
# hello

# 10. lstrip()
print("  hello".lstrip())
# hello

# 11. count()
print("banana".count("a"))
# 3

# 12. startswith()
print("python".startswith("py"))
# True

# 13. endswith()
print("python".endswith("on"))
# True

# 14. replace()
print("hello world".replace("world", "python"))
# hello python

# 15. index()
print("python".index("t"))
# 2

# 16. swapcase()
print("HeLLo".swapcase())
# hEllO

# 17. find()
print("python".find("t"))
# 2

# 18. rfind()
print("banana".rfind("a"))
# 5

# 19. rindex()
print("banana".rindex("a"))
# 5

# 20. removesuffix()
print("hello.py".removesuffix(".py"))
# hello

# 21. removeprefix()
print("Mr.Ravi".removeprefix("Mr."))
# Ravi

# 22. center()
print("hi".center(6, "*"))
# **hi**

# 23. ljust()
print("hi".ljust(5, "-"))
# hi---

# 24. rjust()
print("hi".rjust(5, "-"))
# ---hi

# 25. zfill()
print("42".zfill(5))
# 00042

# 26. isalpha()
print("hello".isalpha())
# True

# 27. isdigit()
print("123".isdigit())
# True

# 28. isalnum()
print("abc123".isalnum())
# True

# 29. isspace()
print("   ".isspace())
# True

# 30. islower()
print("hello".islower())
# True

# 31. isupper()
print("HELLO".isupper())
# True

# 32. istitle()
print("Hello Python".istitle())
# True

# 33. isdecimal()
print("123".isdecimal())
# True

# 34. isnumeric()
print("123".isnumeric())
# True

# 35. isidentifier()
print("my_name".isidentifier())
# True

# 36. isprintable()
print("hello".isprintable())
# True

# 37. isascii()
print("hello".isascii())
# True

# 38. casefold()
print("HELLO".casefold())
# hello

# 39. encode()
print("hello".encode())
# b'hello'

# 40. expandtabs()
print("a\tb".expandtabs(4))
# a   b

# 41. format()
print("My age is {}".format(25))
# My age is 25

# 42. format_map()
print("{name}".format_map({"name": "Ravi"}))
# Ravi

# 43. join()
print("-".join(["a", "b", "c"]))
# a-b-c

# 44. partition()
print("a-b-c".partition("-"))
# ('a', '-', 'b-c')

# 45. rpartition()
print("a-b-c".rpartition("-"))
# ('a-b', '-', 'c')

# 46. translate()
table = str.maketrans("a", "x")
print("banana".translate(table))
# bxnxnx

# 47. maketrans()
table = str.maketrans("a", "x")
print(table)
# {97: 120}