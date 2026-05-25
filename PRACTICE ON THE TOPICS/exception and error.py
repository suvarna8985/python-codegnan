#Exceptional and Error handlin practice
#1Write a program to divide two numbers.
#Handle the case where the denominator is 0.
'''while True:
    try:
        num1=int(input())
        num2=int(input())
        print(num1/num2)
    except ZeroDivisionError:
        print("Can not divide by zero")
    except ValueError:
        print("Invalid input. Please enter numbers only")
    else:
        print("Divide successful")
    finally:
        print("program finished") '''

#Write a program to convert input into an integer.
#If input is not a number, print Invalid Input

'''while True:
    try:
        num=int(input())
        print(num)
    except ValueError:
        print("Invalid input")
    else:
        print("coorect num")
    finally:
        print("Program Executed")'''

##1 2 3 4 5 index 3
'''try:
    numbers = list(map(int, input("Enter numbers: ").split()))
    print(numbers[3])

except IndexError:
    print("Index out of range")

except ValueError:
    print("Invalid input")

else:
    print("Successfully executed")

finally:
    print("Program finished")'''
#or same both 1 2 3 index 5
'''while True:
    try:
        numbers=list(map(int,input("Enter numbers:").split()))
        print(numbers[3])
    except IndexError:
        print("index out of range")
    except ValueError:
        print("Invalid input")
    else:
        print("successfully")
    finally:
        print("program finished")'''

#Given a dictionary and a key, print the value.
#If the key does not exist, print Key not found.

'''while True:
    try:
        details={"name":"Ram","age":25}
        key = input("Enter key")
        print(details[key])
    except KeyError:
        print("Key does not exist")
    else:
        print("Successfully came")
    finally:
        print("Program finished")'''

#Write a program to open a file.
#If the file does not exist, print File not found.

'''while True:
    try:
        filename=input("Enter file name")
        file=open(filename,"r")
        data=file.read()
        print(data)
    except FileNotFoundError:
        print("File not found")
    else:
        print("file openend successfully")
    finally:
        print("Program finished")'''

















        
    
