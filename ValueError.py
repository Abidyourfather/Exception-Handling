try :
    num = int(input("Enter a number : "))
    print(num)
except ValueError as VE:
    print("Exception:", VE)