# **File I/O Task 1:**
# Write a program that:
# - Takes user input for **name**, **age**, **email** and **track**.
# - Raises the exception if the age is **less than 20**.
#     - valueError if the age is not an integer.
# - Validates the inputs to ensure correctness as follows:
#     - Name and track must only contain alphabetic characters and spaces.
#     - Age must be a positive integer.
#     - Email must follow a standard email format (e.g., contain "@" and ".").
# - Writes the data to a file called **`users.txt`** in the format:
#         `"Name: John, Age: 25, Email:user@gmail.com Track: Power BI"`
# - Read the content from **`users.txt`**  and print each line in **uppercase**.
# - Counts the number of words and Prints the **total count**.
# - catch any exception occurred and display a **custom error message**.
try:
    name=input("Enter your name: ")
    age =input("Enter your age: ")
    email=input("Enter your email: ")
    track =input("Enter your track: ")
    if not name.isalpha():
        raise ValueError("name must contain letters only")

    if not age.isdigit():
        raise ValueError("age must be integer")
    age = int(age)
    if age < 20:
        raise ValueError("age must be greter than 20")

    if "@" not in email or "." not in email:
        raise ValueError("invalid email format")

    if not track.isalpha():
        raise ValueError("track must contain letters only")

  
    with open("users.txt", "a") as f:
        f.write(f"Name: {name}, Age: {age}, Email: {email}, Track: {track}")

    with open("users.txt", "r") as f:
        lines = f.readlines()

    count=0
    for line in lines:
        print(line.upper())
        count+=len(line.split())

    print("total words:",count)

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected error:", e)

# **Task 2:**
# Write a Python program that:
# 1. Asks the user for a **file name**.
# 2. **Read the file** and display its contents.
# 3. **Handles exceptions**:
#    - If the file does not exist (`FileNotFoundError`), display an error message.
#    - Allow the user to **try again** if an error occurs.
# 4. **If the file is read successfully**, print its contents and exit the program.

### Example Input:
    # Enter file name: example.txt
### Example Output:
    # Contents of example.txt:
    # Hello, this is a sample file.

### Error Example:
    # Enter file name: missing.txt
    # Error: File 'missing.txt' not found.
    # Would you like to try again? (yes/no): yes
while True:
    filename=input("enter file name: ")
    try:
        with open(filename, "r") as f:
            contents = f.read()
        print(f"Contents of {filename}:")
        print(contents)
        break 
 
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        again=input("Would you like to try again? (yes/no): ")
        if again != "yes":
            break