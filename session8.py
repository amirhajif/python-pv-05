def multiply_three(n):
    return n*3

# def multiply_two(n):
#     return n*2

def is_even(n):
    if n%2==0:
        return True
    else:
        return False

    
# 3x + 2x 
# multiply_two(10)
# result = multiply_three(10) 
# print(result)
# print(multiply_three(10)+multiply_two(10))


def sum_from_zero(n):
    if n==0:
        return 0
    else:
        return n+sum_from_zero(n-1)

def factoriel(n):
    if n==1:
        return 1
    else:
        return n*factoriel(n-1)


def print_foods(*foods):
    # print(foods)
    for food in foods:
        print(food)

def introduce_foods(**foods):
    for food,price in foods.items():
        print(f"{food} ---> {price}")

# introduce_foods(burger=1000,sandwich=2000,pizza=3000)
# print_foods("burger","pizza","sandwich","salad")


def multiply_two(n):
    return n*2


# m2 = lambda n:n*2
# rect_angle_area = lambda tol,arz:tol*arz

# print(m2(10))


def is_even(n):
    return n%2==0
    # if n%2==0:
    #     return True
    # else:
    #     return False


# is_even_lambda = lambda n:n%2==0

numbers = [1,2,3,4,5,6]

# pow2_numbers = []

# for number in numbers:
#     pow2_numbers.append(number**2)

# print(pow2_numbers)

# MAP
# pow2_numbers = list(map(lambda number:number**2,numbers))
# print(pow2_numbers)

# FILTER
# filtered_numbers = list(filter(is_even,numbers))
# filtered_numbers = list(filter(lambda number:number%2==0,numbers))
# print(filtered_numbers)

# import functions


# functions.say_bye()
# functions.say_hello()


# import functions as f

# f.say_hello()


# from functions import say_hello as sh,say_bye as sb

# sh()
# sb()

# import math


# print(math.radians(180))
# print(math.factorial(5))

# import time

# print("please wait to load .........")
# time.sleep(3)
# print("hello to my class")

# print(time.time())


# import datetime


# now = datetime.datetime.now()
# print(now.strftime("%y"))

# import random

# print(random.randint(10,100))

# users = ["amir","ali","reza","ahmad"]
# print(random.choice(users))

# from shamsi import JulianDay, SOLAR_DAYS_NAME, SOLAR_MONTHS_NAME

# # 1. Convert Gregorian to Solar Date
# # Input: Year, Month, Day
# solar_date = JulianDay.to_solar(2025, 12, 1)
# print(f"🌞 Solar Date: {solar_date}")  # Output: [day, month_index, year]
