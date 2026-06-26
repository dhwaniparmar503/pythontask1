# Sum of two numbers
number1 = int(input("Enter number 1 :"))
number2 = int(input("Enter number 2 :"))
sum = number1 + number2
print(f"The sum is : {sum}")


# Odd or Even checker
n = int(input("Enter a number :"))
if n % 2 == 0:
    print("The number is Even.")
else:
    print("The number is Odd.")


# Factorial calculation
num = int(input("Enter a number :"))
factorial = 1
if num < 0:
    print("Factorial does not exist.")
elif num ==0 or num ==1:
    print(f"The factorial of {num} is 1")
else:
    for i in range(2, num+1):
        factorial *= i
    print(f"The factorial of {num} is {factorial}")


# Fibonacci sequence- Generate first n numbers
n = int(input("Enter term number of fibonacci series :"))
f1=0
f2=1
c=2
if n==1:
    print(f1)
elif n==2:
    print(f1, '\n', f2, sep='')
else:
    print(f1, '\n', f2, sep='')
    while c<n:
        f= f1+f2
        print(f)
        f1,f2= f2, f
        c+=1


# String reverse
text = input("Enter a string :")
reversed_text = text[::-1]
print(reversed_text) 


# Palindrome Check
s =input("Enter a string :")
if s == s[::-1]:
    print("It is Palindrome")
else:
    print("Not a Palindrome")


# Leap year check
year = int(input("Enter a year :"))
if (year % 4 == 0) :
    print(year, "is a Leap year.")
else:
    print("Not a leap year.")


# Armstrong number
n = int(input("Enter a number :"))
order =len(str(n))
sum = sum(int(digit)**order for digit in str(n))
if n == sum:
    print(f"{n} is an Armstong number")
else:
    print(f"{n} is not an Armstrong number")