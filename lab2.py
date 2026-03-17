# 6 - Create a list of integers from 1 to 10. Write a script to:
# - Print the first and last elements.
# - Reverse the list.
# - Find the sum of all elements.
l1=[1,2,3,4,5,6,7,8,9,10]
print(l1[0],l1[-1])
l1.reverse()
print(l1)
s=0
for x in l1:
    s+=x
print(f"sum of all elements={s}")

# 7-  Write a Python script to:
# - Take a string input from the user.
# - Convert the string to uppercase.
# - Count the number of vowels in the string.
# - Reverse the string.
# - Check if the string is a **palindrome**
# --  example: madam
word=input("enter string")
print(word.upper())
vowels="aeiouAEIOU"
count = 0
for ch in word:
    if ch in vowels:
        count += 1

print(f"number of vowels:{count}")
reversed_word="".join(reversed(word))
print(f"reversed: {reversed_word}")
if word.lower() == reversed_word.lower():
    print("palindrome")
else:
    print("not a palindrome")

# 8- Write a program to allow the user to input any number and display its multiplication table 
# for this number from 1 to 12
num=int(input("enter any number"))
for x in range(1,13):
    print(x*num)

### 1- Create a set of the first five even numbers. Write a script to:
# - Add a new number to the set.
# - Remove a number from the set.
# - Check if a specific number exists in the set.
# - Perform a union and intersection with another set `{2, 4, 6, 8, 10}`.
set1={2,4,6,8,10}
set1.add(12)
set1.remove(2)
print(1 in set1)
set2={2, 4, 6, 8, 10}
z=set1.union(set2)
x=set1.intersection(set2)

### 2- Unique Visitors Tracker
# Create a set to track unique website visitors. Write a script to:
# - Add new visitors to the set.
# - Check if a visitor has already visited.
# - Remove a visitor from the set.
visitor={"donia","mohamed","ahmed"}
visitor.add("hana")
print("donia" in visitor)
visitor.remove("ahmed")

# Implement a function that checks if a password is weak by comparing it to a predefined set of common passwords.
# **Common passwords:**
# - `"123456"`, `"password"`, `"123456789"`, `"12345"`, `"12345678"`, `"qwerty"`
# - `"1234567"`, `"111111"`, `"123123"`, `"abc123"`, `"password1"`, `"1234"`
def weekPass():
    user_pass=input("enter the password")
    common_passwords={"123456","password", "123456789", "12345", "12345678", "qwerty","1234567", "111111", "123123", "abc123", "password1", "1234"}
    if user_pass in common_passwords:
       print("week password")
weekPass()

## **Task 1: Working with Tuples**
# Create a tuple of five different fruits. Write a script to:
# - Print the first and last fruit.
# - Slice the tuple to get the first three fruits.
# - Count the occurrences of a specific fruit.
# - Try modifying the tuple and handle the error gracefully.
thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple[0],thistuple[-1])
print(thistuple[0:3])
print(thistuple.count("apple"))
try:
    thistuple[0]="mango"
except TypeError as e:
    print(f"Error: {e}")
## **Task 2: Tuple-Based Stock Price Analysis**
# Given a tuple of stock prices for a week, write a script to:
# - Find the highest price.
# - Find the lowest price.
# - Calculate the average price.
#     -  `Output`:
#     -	Highest Price: 162
#     -	Lowest Price: 145
#     -	Average Price: 154.00
stock_prices = (150, 162, 145, 155, 158, 149, 161)
print(f"Highest Price: {max(stock_prices)}")
print(f"Lowest Price: {min(stock_prices)}")
avg=sum(stock_prices) / len(stock_prices)
print(f"Average Price: {avg}")