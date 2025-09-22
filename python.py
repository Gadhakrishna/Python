# 1. Accept a number from the user and check whether it is even or odd.
num=int(input("Enter a number: "))

if num%2==0:
    print("It's an even number")
else:
    print("It's an odd number")

# 2. Accept mark from the user and print the grade based on conditions: 90+ A, 75-89 B, 50-74 C, Below 50 Fail
marks=int(input("Enter the marks: "))

if marks>=90:
    print("Grade: A")
elif marks>=75:
    print("Grade: B")
elif marks>=50:
    print("Grade: C")
else:
    print("Grade: Fail")

# 3. Accept a number from the user and print whether it is positive, negative, zero.
num=int(input("Enter a number: "))

if num > 0:
    print("It's a positive number")
elif num < 0:
    print("It's a negative number")
else:
    print("It's zero")        

# 4. Write a program to find the largest of three numbers using if-elif-else.
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
c=int(input("Enter third number: "))

if a>=b and a>=c:
    print("Largest number: ",a)
elif b>=a and b>=c:
    print("Largest number: ",b)
else:
    print("Largest number: ",c)

# 5. Print the multiplication table of a given number using a for loop.
n=int(input("Enter a number: "))

for i in range(1,11):
    print(n, "X",i, "=", n*i)

# 6. Calculate the sum of first N natural numbers using a while loop.
n=int(input("Enter N: "))
sum=0;
i=1;

while i<=n:
    sum+=i
    i+=1
print("Sum= ",sum)

#7. Accept a string from the user and check if it is a palindrome.
s=input("Enter a string: ")

if s==s[::-1]:
    print("It's a palindrome")
else:
    print("It's not a palindrome")

#8. Print numbers from 1 to 20, but: Skip 5 using continue, Stop completely when number reaches 15 using break.
for i in range(1,21):
    if i==5:
        continue    # skip 5
    if i==15:
        break       # stop at 15
    print(i)

#9. Use the math module to calculate: Square root of a number, Factorial of a number.
import math
n=int(input("Enter a number: "))

print("Square Root: ",math.sqrt(n))
print("Factorial: ",math.factorial(n))

#10. Rock-Paper-Scissors Game. Use random.randint(1,3) for computer's choice: 1-Rock, 2-Paper, 3-Scissors . Accepet user choice(Rock/paper/Scissors). Decide and print Winner/Tie/Lose.
import random

print("Choices: Rock, Paper, Scissors")
user_choice=input("Enter your choice: ").lower()

comp_choice_num=random.randint(1,3)
if comp_choice_num==1:
    comp_choice="rock"
elif comp_choice_num==2:
    comp_choice="paper"
else:
    comp_choice="scissors"
print("Computer chose: ",comp_choice)

if user_choice==comp_choice:
    print("It's a Tie")
elif (user_choice == "Rock" and comp_choice == "Scissors") or \
     (user_choice == "Paper" and comp_choice == "Rock") or \
     (user_choice == "Scissors" and comp_choice == "Paper"):
    print("You Win!")
else:
    print("You Lose!")       
