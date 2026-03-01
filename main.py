def first_function():
 pass

class Human:
 pass

print(first_function.__name__)
# 'first_function'

print(Human.__name__)
# 'Human'

intro_list = []
for method in dir(intro_list):
 print(method)