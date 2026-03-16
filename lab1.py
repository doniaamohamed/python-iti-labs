name="donia"
print(f"hello {name}")

favnum=10
print(f"my fav number is {favnum}")

radius=5
pi=3.14
volume=4/(3*radius*pi*3)
print(f"volume of sphere with radius 5 = {volume}")
#radius and volume in centimeter

x=27
y=15
print(x+y)
print(x-y)
print(x*y)
print(x/y)

num=int(input("enter number"))
if num %2==0:
  print("number is even")
else:
  print("number is odd")

num1=int(input("enter first number"))
num2=int(input("enter second number"))
num3=int(input("enter third number"))
print("larg number :",max(num1,num2,num3))

tempC=int(input("enter temp in c"))
tempF=(9/5)*tempC+32
print(f"temp in fahrenheit: {tempF}")

p=int(input("enter principle"))
r=int(input("enter rate"))
t=int(input("enter time"))
si=(p*r*t)/100
print(f"si= {si}")

num9=int(input("enter num of days"))
s=num9*24*60*60
print(f"num of seconds= {s}")

pnum=int(input("enter number"))
is_prime = True
if pnum<2:
    is_prime = False
else:
    for i in range(2,pnum):
        if pnum %i== 0:
            is_prime = False
            break

if is_prime:
    print("num is prime")
else:
    print("num not prime")

tnum=int(input("enter total number of students"))
d=int(input("enter number of students per group"))
res=tnum//d
if res*d !=tnum:
    res+=1
print(f"num of groups: {res}")

word1="iti zagazig iti"
# word1=input("enter any string")
i=word1.count("iti")
print(f"num of iti in string = {i}")

word=input("enter a word:")
vowels="aeiou"
brief=""
for ch in word: 
 if ch not in vowels:
     brief +=ch
print(f"brief version: {brief}")

count = 0
for ch in word:
    if ch in vowels:
        count += 1

print(f"number of vowels:{count}")