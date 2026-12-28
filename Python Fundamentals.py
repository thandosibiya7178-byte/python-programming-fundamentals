#Question 1
number=0
positive=0 #counter for positive numbers
negative=0 #counter for negative numbers
zero=0 #counter for numbers that are 0
while number!=-1:
     if number!=-1:
          number=int(input("Enter a number:"))
     if number!=-1:
          if number>0:
               print("Positive")
          positive+=1

     elif number<0:
               print("Negative")
               negative+=1
     else :
               print("Zero")
               zero+=1
print("Number of positive digits: ", positive)
print("Number of negative digits: ", negative)
print("Number of digits that are 0: ",zero)




    
#Question 2
number=int(input("Enter a number between 1 and 10 :"))
if number<1 or number>10:
    print("Error, the number is outside of the required range.")
else:
    for i in range(1,11):
        print(number,"x" ,i,"=", number*i)
        

#Question 3

for number in range(1,51):
    if number%3==0 and number%5==0:
        print("FizzBuzz")
    elif number%3==0:
        print("Fizz")
    elif number%5==0:
        print("Buzz")
    else:
        print(number)
#Question 4     
for n in range(5): #the rows
    for column in range(n+1): #the number of * per row correlates with the row number(value of n)
        print("* ", end="") #'end' helps me ensure that there's no new line character added
                            #so that every * per iteration can print on the same line.
    print() # go to next line 
    
    #Question 5
mark=int(input("Enter a mark between 0 and 100: "))

if mark<0 or mark>100:
    print("Error, enter a mark between 0 and 100.")
else: 
    if mark>=75 and mark<=100:
        print("Distinction")
    elif mark>=60 and mark<=74:
        print("Credit")
    elif mark>=50 and mark<=59:
        print("Pass")
    else:
        print("Fail")

    
    #Question 6
positives=0
number=1 #I initialized number to 1 as a placeholder value to ensure the while 
#loop condition 'number != 0' is satisfied on the first iteration, allowing the loop to start.

while number!=0:
    number=int(input("Enter an integer: "))
    if number>0:
        positives+=number
print("Sum of positive numbers: ", positives)
#Question 7
number=int(input("Enter a positive integer greater than 1: "))
if number>1:
    if number==2:
        print("Prime number")
    else:
        for i in range(2,number): #start from 2 because every number is divisible by 1
            if number%i==0:
             print("Not a prime number")
             break; #if this condition is met, the code must not be executed further otherwise it'll execute the else.
        else:
            print("Prime number")
#use for....else so that it enters the for loop, 
# checks all numbers in the range against that if condition, then if that condition isn't met, 
# it leaves the for loop and executes the else
#Question 8
number=88
guess=0
while guess!=number:
    guess=int(input("Guess the number: "))
    if guess>number:
        print("Too high")
    elif guess<number:
        print("Too low")
    else:
        print("Correct!")