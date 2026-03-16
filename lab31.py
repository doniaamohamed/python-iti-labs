# num1=int(input("enter num1"))
# num2=int(input("enter num2"))
# op=input("enter operation")
# if op=='add':
#     print("result=",num1+num2)
# elif op=="multiply":
#       print("result=",num1*num2)
# elif op=="subtract":
#       print("result=",num1-num2)
# else:
#      print("")

# Please write a program which asks for the hourly wage, hours worked, and the day of the week. 
# The program should then print out the daily wages, which equal hourly wage multiplied by hours worked,
# except on Sundays when the hourly wage is doubled.
# hwage=float(input("enter hourly wage"))
# hworked=int(input("enter hours worked"))
# day=input("enter the day of the week")
# if day=="Sunday":
#      print("the daily wages = ",2*hwage*hworked)
# else:
#       print("the daily wages = ",hwage*hworked)

# num=int(input("enter integer num"))
# if num%3==0 and num%5==0:
#      print("FizzBuzz")
# elif num%5==0:
#      print("Buzz")
# elif num%3==0:
#      print("Fizz")

# Please write a program which keeps asking the user for a PIN code until they type in the correct one, 
# which is 4321. The program should then print out the number of times the user tried different codes.
# correct= 4321
# s=1
# pin=int(input("enter the PIN code"))
# while(correct!=pin):
#      pin=int(input("wrong"))
#      s+=1
# else:
#      print(f"Correct! It took you {s}attempts")

# 5) write a function which has an input of string from user then it return the same string reversed.
def rev(word):
     return "".join(reversed(word))
m= "hello"
r= rev(m)
# print(r)

# 6) Please write a function named greatest_number, which takes three 
# arguments. The function returns the greatest in value of the three. 
# [without using max function, and solve it in two ways]
def greatest_number(num1,num2,num3):
     if num1>num2 and num1>num3:
          return num1
     elif num3>num2 and num3>num1:
          return num3
     else:
          return num2
# print(greatest_number(6,0,9))

# 7) Write a function sum_series(n) that calculates the sum of the 
# series: 1 - 2 + 3 - 4 + 5 - ... up to n
def sum_series(n):
    sum=0
    for i in range(1,n+1):
        if i%2 ==0:
            sum-=i
        else:
            sum+=i
    return sum
print(sum_series(3))

# 8) Write a Python function to calculate the factorial of a number (a 
# non-negative integer). The function accepts the number as an argument.
def factorial(n):
    if n==0 or n == 1:
        return 1
    elif n>1:
       return n *factorial(n-1)
    
print(factorial(5))
