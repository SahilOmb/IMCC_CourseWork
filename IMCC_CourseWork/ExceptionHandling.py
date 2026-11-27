try:
    print(x)
except:
    print("error")

try:
    print(x)
except NameError:
    print("error var not defined")
except:
    print("an exception occured")

try:
    password = input("enter password :")
    if len(password) < 8:
        raise ValueError("password must be have 8 char")
    print("valid password")
except ValueError as e:
    print(e)
try:
    marks = float(input("Enter your marks (0-100): "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    if marks >= 90:
        print("Grade: A")
    elif marks >= 75:
        print("Grade: B")
    elif marks >= 50:
        print("Grade: C")
    else:
        print("Grade: D")

except ValueError as e:
    print("Error:", e)
#write a code for calculator and handle all the exception 

 