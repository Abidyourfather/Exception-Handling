try:
    num1 = int(input("Enter a number : "))
    num2 = int(input("Enter a number : "))
    result = num1/num2 
    print("Result of num1 and num2 is : ", result)

except ValueError:
    print("Please enter a number. Not text")
except ZeroDivisionError:
    print("Division by zero cant be possible.")
except: 
    print("Some error happen")
else:
    print("No error occured")
finally:
    print("I will execute no matter what happens. Hahaha!!!!")