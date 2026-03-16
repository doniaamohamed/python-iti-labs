### **1. squares numers:**
# - Create a dictionary where keys are the first 5 natural numbers and values are their squares.
# - Write a script to:
#   - Print all keys and their respective values.
#   - Add a new key-value pair: `6: 36`.
#   - Check if a specific key (e.g., 4) exists in the dictionary.
d1={1:1,2:4,3:9,4:16,5:25}
for key,value in d1.items():
    print(key,":",value)
d1[6]=36
if 4 in d1:
    print("key 4 exists")
else:
    print("key not found")

### **2. Student Grades:**
# - Create a dictionary to store student names as keys and a list of their grades as values.
# - Write a script to:
#   - Calculate the average grade for each student.
#   - Find the student with the highest average.
students={"donia":[80, 90, 85],"hager":[60, 95, 81],"hana":[86, 70, 75]}
top_student =""
highest_avg=0
for name,grades in students.items():
    avg=sum(grades) / len(grades)
    if avg>highest_avg:
        highest_avg =avg
        top_student =name
print("top student:",top_student)



### **3. Shopping Cart:**
# - Implement a shopping cart using a dictionary where keys are product names and values are their prices.
# - Write a script to:
#   - Add items to the cart.
#   - Calculate the total price of items in the cart.
cart = {"chocolate":40}
cart["milk"] = 20
cart["bread"] = 15
cart["eggs"] = 30
sum=sum(cart.values())
print("Total price:",sum)

### **4. Employee Database:**
# - Create a list of dictionaries where each dictionary represents an employee with attributes:
#   - `name`, `age`, and `department`.
# - Write a script to:
#   - Filter employees by a specific department.
#   - Find the average age of employees.
employees =[{"name":"ahmed","age":25,"department":"IT"},{"name":"loly","age":35,"department":"CS"},
    {"name":"lina","age":30,"department":"AI"},{"name":"donia","age":20,"department":"IT"}]
for emp in employees:
    if emp["department"] == "IT":
        print(emp)
s=0
for emp in employees:
    s+=emp["age"]
avg_age =s /len(employees)
print("avg age:",avg_age)
