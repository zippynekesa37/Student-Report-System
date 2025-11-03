# For loop with a string
# s = ["python", "for", "programming", "This is handson practice"]

# for i in s:
#     print(i)
    
# s = "python"
# for i in s:
#     print(i)
    
#Using range() with the for loop
# for i in range(0, 11, 2):
#     print(i)
    
# Control statements with the for loop
# Print all letters except 'n' and 'm'
# for a in "pythonforprogramming":
#     if a == 'n' or a == 'm':
#         continue
#     print(a)
    
# Break statement - stops at given values
# for a in "pythonprogramming":
#         if a == 'n' or a == 'm':
#             break
#         print(a)
        
#Pass Statement - helps print an empty loop
# for b in "pythonprogramming":
#     pass
# print(b)

# Else statement with for loop

# for i in range(1,4):
#     print(i)
# else:
#     print('No break\n')

# Using Enumerate with for

# a = ["code", "execute", "output", "input", "display"]
# for i, j in enumerate(a):
#     print(i, j)
    
    
#Nested for loops

for i in range(1,4):
    for j in range(1,4):
        print(i, j)