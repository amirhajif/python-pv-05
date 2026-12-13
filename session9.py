# names1 = ["amir","ali","reza"]
# names2 = ["reza","mohammad","jafar"]

# show same names
# for name in names1:
#     for second_name in names2:
#         if name == second_name:
#             print(name)
            
# for name in names1:
#     if name in names2:
#         print(name)

# for i in range(0,4):
#     for j in range(0,4):
#         if i==0 or i==3 or j==0 or j==3:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print("")

# is_even = lambda n:n%2==0

# print(is_even(5))

# import os

# print(os.getcwd())

# # os.chdir("folder2")
# # print(os.getcwd())

# os.chdir("folder1/folder1-2")
# print(os.getcwd())

# os.chdir("../../folder2/folder2-3")
# print(os.getcwd())

# os.chdir("../../folder3")
# print(os.getcwd())

# # os.makedirs("folder3-1")
# os.chdir("../")
# print(os.getcwd())


# os.rename("data.txt","data.py")


file = open("products.txt","r")
# print(file.read())
# print(file)
# file = open("folder3/data.txt")

# for line in file:
#     print(line.strip())

# list_of_products = file.readlines()

# print(list_of_products)
# cleaned_data = []
# for product in list_of_products:
#     cleaned_data.append(product.strip())
    

# print(cleaned_data)

# cleaned_data = list(map(lambda product:product.strip(),list_of_products))
# print(cleaned_data)

# file = open("data.txt","w")
# file.write("apple\nsamsung\nxiaomi")
# file.write("\nlg\npoco")

file = open("data.txt","a")
file.write("\nlg\npoco")
