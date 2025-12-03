# 1) Take 3 numbers and print the largest number
 
#num1=int(input("Enter first number: "))
# num2=int(input("Enter second number: "))
# num3=int(input("Enter third number: "))
# if (num1 >= num2) and (num1 >= num3):
#    print(f"{num1} is the largest number")
# elif (num2 >= num1) and (num2 >= num3):
#     print(f"{num2} is the largest number")
# else:
#     print(f"{num3} is the largest number")
#==================================================================================================================
#2)Take a month number (1–12) and print the month name 

# month=int(input("Enter month number (1-12): "))
# if month==1:
#     print("January")
# elif month==2:
#     print("February")
# elif month==3:
#     print('March')
# elif month==4:
#     print('''April''')
# elif month==5:
#     print('May')
# elif month==6:
#     print('June')
# elif month==7:
#     print('July')
# elif month==8:
#     print('August')
# elif month==9:
#     print('September')
# elif month==10:
#     print('October')
# elif month==11:
#     print('November')
# elif month==12:
#     print('December')
# else:
#     print("Invalid month number")
#==================================================================================================================

#3) Write a program to swap two variables
 
# a=int(input("Enter value of a: "))
# b=int(input("Enter value of b: "))
# if a==b:
#     print("Both values are equal, no need to swap")
# else:
#     a,b=b,a
#     print(f"After swapping, value of a: {a}, value of b: {b}")
#==================================================================================================================

#4) You are developing a simple ticket booking system for a movie theatre. The ticket
# price depends on the age of the person and whether they have a membership card. If
# the person is under 12, the ticket is free. If the person is between 12 and 60: if they
# have a membership card, the ticket costs Rs. 150. If not, the ticket costs Rs 200. If the
# person is above 60, they get a senior citizen discount, and then ticket costs Rs 100.
# Write a python program using nested if-else to calculate and print the ticket price
# based on the users age and membership status. 



# age=int(input("Enter your age: "))
# membership=input("Do you have a membership card? (yes/no): ").strip().lower()
# if age<12:
#     ticket_price=0
#     print("Ticket is free for children under 12.")
# if 12<=age<=60:
#     if membership=='yes':
#         ticket_price=150
#     else:
#         ticket_price=200
#     print(f"Ticket price is Rs. {ticket_price}.")
# if age>60:
#     ticket_price=100
#     print(f"Ticket price for senior citizens is Rs. {ticket_price}.")

#==================================================================================================================

#5) 5. A utility company charges different rates based on electricity usage:
# If usage < 100 units then cost Rs 5 per unit
# If usage is between 100 to 300 units:
# First 100 units: Rs 5
#  Next units: Rs 8
# If usage is > 300 units:
#  First 100: Rs 5
#  Next 200: Rs 8
#  Remaining: Rs 10


# usage=int(input("Enter electricity usage in units: "))
# if usage<100:
#     cost=usage*5
#     print(f"Total cost is Rs. {cost}")
# elif 100<=usage<=300:
#     cost=100*5 + (usage-100)*8
#     print(f"Total cost is Rs. {cost}")
# else:
#     cost=100*5 + 200*8 + (usage-300)*10
#     print(f"Total cost is Rs. {cost}")
#==================================================================================================================

#6)Write a complete Python program that:
#  Asks Player 1 to enter their move ( input: rock, paper, or scissors)
#  Asks Player 2 to enter their move ( input: rock, paper, or scissors)
#  Uses only nested if and else statements
#  Prints who wins or if it's a tie

# player1_move=input("Player 1, enter your move (rock, paper, or scissors): ").strip().lower()
# player2_move=input("Player 2, enter your move (rock, paper, or scissors): ").strip().lower()
# if player1_move==player2_move:
#     print("It's a tie!")
# else:
#     if player1_move=='rock':
#         if player2_move=='scissors':
#             print("Player 1 wins!")
#         else:
#             print("Player 2 wins!")
#     elif player1_move=='paper':
#         if player2_move=='rock':
#             print("Player 1 wins!")
#         else:
#             print("Player 2 wins!")
#     elif player1_move=='scissors':
#         if player2_move=='paper':
#             print("Player 1 wins!")
#         else:
#             print("Player 2 wins!")
#     else:
#         print("Invalid move by Player 1.")
#==================================================================================================================

#7) A school decided to replace the desks in three classrooms. Each desk sits two
# students. Given the number of students in each class, print the smallest possible
# number of desks that can be purchased. The program should read three integers: the
# number of students in each of the three classes, a, b and c respectively.
# Hint: In the first test there are three groups. The first group has 20 students and thus
# needs 10 desks. The second group has 21 students, so they can get by with no fewer
# than 11 desks. 11 desks are also enough for the third group of 22 students. So, we
# need 32 desks in total.


# a=int(input('enter no. of students in class A:'))
# b=int(input('enter no. of students in class B:'))
# c=int(input('enter no. of students in class C:'))
# if a%2!=0:
#     a+=1
# if b%2!=0:
#     b+=1
# if c%2!=0:
#     c+=1
# desk=a//2
# print(f'desks required for class A:{desk}')
# desk=b//2
# print(f'desks required for class B:{desk}')
# desk=c//2
# print(f'desks required for class C:{desk}')
# total_desks=(a//2)+(b//2)+(c//2)
# print(f'final total desks required:{total_desks}')
#==================================================================================================================
#8) In a smart building lift system, the lift is currently at floor 5. A person presses
# floor 3. Write a program to decide and display whether the lift should go up, go
# down, or stay at current floor.

# current_floor=int(input("Enter the current floor (0-10): "))
# desired_floor=int(input("Enter the desired floor (0-10): "))
# if 0<=current_floor<=10 and 0<=desired_floor<=10:
#     if desired_floor>current_floor:
#         print(f"Move up {desired_floor - current_floor} floors.")
#     elif desired_floor<current_floor:
#         print(f"Move down {current_floor - desired_floor} floors.")
#     else:
#         print("You are already on the desired floor.")

#==================================================================================================================

#9). Write a Python program that takes a number as input, first checks if it is positive
# if yes then check whether it is even or odd.

# num=int(input('enter a number:'))
# if num>0:
#     print('the number is positive')
#     if num%2==0:
#         print('the number is even')
#     else:
#         print('the number is odd')
# else:
#     print('the number is negative or zero')
#==================================================================================================================
#10) Take two numbers and find the greater of the two. If they are equal, check if the
#number is positive, negative, or zero.


# num1=int(input("Enter first number: "))
# num2=int(input("Enter second number: "))
# if num1>num2:
#     print(f"{num1} is greater than {num2}")
# elif num2>num1:
#     print(f"{num2} is greater than {num1}")
# elif num1==num2:
#     print("Both numbers are equal")
#     if num1>0:
#         print("Both numbers are positive")
#     elif num1<0:
#         print("Both numbers are negative")
#     else:
#         print("Both numbers are zero")
# else:
#     print("Invalid input")
#==================================================================================================================

#11) Accept input from user If given number is a multiple of both 3 and 5 prints "Fizz
# Buzz" instead of number If given number is a multiple of 3 but not 5 prints "Fizz"
# instead of number If given number is a multiple of 5 but not 3 prints "Buzz"instead
# of number If given number is not multiple of 3 or 5 prints value as usual

#  nm=int(input("Enter a number:"))
# if nm%3==0 and nm%5==0:
#     print("FizzBuzz")
# elif nm%3==0:
#         print("Fizz")
# elif nm%5==0:
#         print("Buzz")
# else:
#         print(nm)

#==================================================================================================================
#12)Snapple is a famous tea drink brand from Queens, New York. Each bottle cap
# comes with a silly fun fact.
# Use the random module to create a number from 0 to 5. Then use
# an if/elif/else statement to print out one of these six random Snapple facts:
# 0 - 'Flamingos turn pink from eating shrimp.'
# 1 - 'The only food that doesn't spoil is honey.'
# 2 - 'Shrimp can only swim backwards.'
# 3 - 'A taste bud's life span is about 10 days.'
# 4 - 'It is impossible to sneeze while sleeping.'
# 5 - 'It is illegal to sing off-key in North Carolina.'

# import random
# num=random.randint(0,5)
# if num==0:
#     print('Flamingos turn pink from eating shrimp.')
# elif num==1:
#     print("The only food that doesn't spoil is honey.")
# elif num==2:
#     print('Shrimp can only swim backwards.')
# elif num==3:
#     print("A taste bud's life span is about 10 days.")
# elif num==4:
#     print('It is impossible to sneeze while sleeping.')
# elif num==5:
#     print('It is illegal to sing off-key in North Carolina.')
# else:
#     print('Error: Invalid number generated.')

#==================================================================================================================
#13) A store gives a 20% discount if the total purchase is above RS 1000 AND the
# customer is a member, or a 10% discount if the purchase is above RS 1000 but the
# customer is not a member. Write a program that takes total_amount and
# is_member (True/False) as input and prints the final amount after applying the
# correct discount (or no discount).

# total_amount=float(input("Enter total purchase amount: "))
# is_member=input("Are you a member? (yes/no): ").strip().lower()
# if total_amount>1000:
#     if is_member=='yes':
#         discount=total_amount*0.20
#         final_amount=total_amount-discount
#         print(f"Final amount after 20% discount: Rs. {final_amount}")
#     else:
#         discount=total_amount*0.10
#         final_amount=total_amount-discount
#         print(f"Final amount after 10% discount: Rs. {final_amount}")
# else:
#     print(f"No discount applied. Final amount: Rs. {total_amount}")
#==================================================================================================================

#14) Create a weight conversion program that:
#  Asks the user what their Earth weight is (as a float).
#  Asks the user for a planet number (as an int).
# Then, use an if/elif/else statement to calculate the user's weight on the
# destination planet.
# To calculate the user's weight: destination weight=Earth weight × relative gravity
# Number Planet Relative Gravity
# 1 Mercury 0.38
# 2 Venus 0.91
# 3 Mars 0.38
# 4 Jupiter 2.53
# 5 Saturn 1.07
# 6 Uranus 0.89
# 7 Neptune 1.14
# If the user enters a planet number outside of 1 - 7, print a message that says 'Invalid
# planet number'

# earth_weight=float(input("Enter your Earth weight (in kg): "))
# planet_number=int(input("Enter the planet number (1-7): "))
# if planet_number==1:
#     relative_gravity=0.38
#     destination_weight=earth_weight*relative_gravity
#     print(f"Your weight on Mercury is {destination_weight} kg.")
# elif planet_number==2:
#     relative_gravity=0.91
#     destination_weight=earth_weight*relative_gravity
#     print(f"Your weight on Venus is {destination_weight} kg.")
# elif planet_number==3:
#     relative_gravity=0.38
#     destination_weight=earth_weight*relative_gravity
#     print(f"Your weight on Mars is {destination_weight} kg.")
# elif planet_number==4:
#     relative_gravity=2.53
#     destination_weight=earth_weight*relative_gravity
#     print(f"Your weight on Jupiter is {destination_weight} kg.")
# elif planet_number==5:
#     relative_gravity=1.07
#     destination_weight=earth_weight*relative_gravity
#     print(f"Your weight on Saturn is {destination_weight} kg.")
# elif planet_number==6:
#     relative_gravity=0.89
#     destination_weight=earth_weight*relative_gravity
#     print(f"Your weight on Uranus is {destination_weight} kg.")
# elif planet_number==7:
#     relative_gravity=1.14
#     destination_weight=earth_weight*relative_gravity
#     print(f"Your weight on Neptune is {destination_weight} kg.")
# else:
#     print("Invalid planet number.")
#==================================================================================================================
# #15) WAP which accepts marks of four subjects and display total marks, percentage and
# grade. Hint: more than 70 –> distinction, more than 60 –> first, more than 40 –>
# pass, less than 40 –> fail

# mark1=float(input("Enter marks of subject 1: "))
# mark2=float(input("Enter marks of subject 2: "))
# mark3=float(input("Enter marks of subject 3: "))
# mark4=float(input("Enter marks of subject 4: "))
# total_marks=mark1+mark2+mark3+mark4
# percentage=(total_marks/400)*100
# print(f"Total Marks: {total_marks}")
# print(f"Percentage: {percentage}%")
# if percentage>70:
#     grade="Distinction"
# elif percentage>60:
#     grade="First"
# elif percentage>40:
#     grade="Pass"
# else:
#     grade="Fail"
# print(f"Grade: {grade}")
#==================================================================================================================

#16)Write a program to accept the cost price of a bike and display the road tax to be
# paid according to the following criteria:
# Cost price (in Rs) Tax
# >100000 15%
# >50000 and <=100000 10%
# <=50000 5%

# cost_price=float(input("Enter the cost price of the bike (in Rs): "))
# if cost_price>100000:
#     tax=cost_price*0.15
#     print(f"Road tax to be paid: Rs. {tax}")
# elif 50000<cost_price<=100000:
#     tax=cost_price*0.10
#     print(f"Road tax to be paid: Rs. {tax}")
# elif cost_price<=50000:
#     tax=cost_price*0.05
#     print(f"Road tax to be paid: Rs. {tax}")
# else:
#     print("Invalid cost price.")
#==================================================================================================================

#17)A company decided to give bonus to employee according to following criteria:
# Time period of service Bonus
# More than 10 years 10%
# >=6 and <=10 8%
# Less than 6 years 5%

# time_period=int(input("Enter the time period of service (in years): "))
# salary=float(input("Enter the employee's salary (in Rs): "))
# if time_period>10:
#     bonus=salary*0.10
#     print(f"Bonus to be given: Rs. {bonus}")
# elif 6<=time_period<=10:
#     bonus=salary*0.08
#     print(f"Bonus to be given: Rs. {bonus}")
# elif time_period<6:
#     bonus=salary*0.05
#     print(f"Bonus to be given: Rs. {bonus}")
# else:
#     print("Invalid time period.")
#==================================================================================================================

#18) Ask the user for a subject score. If it's above 90, congratulate him. If it's between
# 50 and 90, suggest improvement. Otherwise, advise on retaking the course

# score=float(input("Enter the subject score: "))
# if score>90:
#     print("Congratulations! Excellent performance.")
# elif 50<=score<=90:
#     print("Good job! There's room for improvement.")
# else:
#     print("You should consider retaking the course for better understanding.")
#==================================================================================================================

#19) Write a program to determine if a candidate is eligible for a job: If the candidate's
# age is >= 18, check if they have a degree. If they have a degree, check their work
# experience: More than 3 years: Display "Highly Eligible." 1-3 years: Display
# "Eligible." Less than 1 year: Display "Under Review."

# age=int(input("Enter the candidate's age: "))
# if age>=18:
#     degree=input("Do you have a degree? (yes/no): ").strip().lower()
#     if degree=='yes':
#         experience=float(input("Enter your work experience (in years): "))
#         if experience>3:
#             print("Highly Eligible.")
#         elif 1<=experience<=3:
#             print("Eligible.")
#         elif experience<1:
#             print("Under Review.")
#         else:
#             print("Invalid experience input.")
#     else:
#         print("Not eligible due to lack of degree.")
# else:
#     print("Not eligible due to age.")
#==================================================================================================================

#20)Accept the age, gender ('M', 'F'), number of days and display the wages accordingly.
# Age            Gender  Wage/day
# >=18and<30       M     700
#                  F     750
# >=30 and <=40    M     800
#                  F     850

# age=int(input("Enter age: "))
# gender=input("Enter gender (M/F): ").strip().upper()
# number_of_days=int(input("Enter number of days worked: "))
# if 18<=age<30:
#     if gender=='M':
#         wage_per_day=700        
#     elif gender=='F':
#         wage_per_day=750
# elif 30<=age<=40:
#     if gender=='M':
#         wage_per_day=800
#     elif gender=='F':
#         wage_per_day=850
# total_wages=wage_per_day*number_of_days
# print(f"Total wages to be paid: Rs. {total_wages}")
#==================================================================================================================

# 21) Write a Python program to simulate a simple ATM with the following
# specifications:
#  Assume the card is valid (is_valid = True)
#  Initial account balance is 50000
#  Correct PIN is 123
#  After entering correct PIN, display the menu:
# 1. Withdraw
# 2. Check Balance
# 3. Exit
#  If user selects 1 then ask amount and deduct from balance
#  If user selects 2 then show current balance
#  If user selects 3 then print “Thank you for visiting”
#  Show proper messages for wrong PIN and invalid option Use nested if-else
# statements only

# is_valid=True
# account_balance=50000
# correct_pin=123
# entered_pin=int(input("Enter your PIN: "))
# if is_valid:
#     if entered_pin==correct_pin:
#         print("Menu:\n1. Withdraw\n2. Check Balance\n3. Exit")
#         option=int(input("Select an option (1-3): "))
#         if option==1:
#             amount=float(input("Enter amount to withdraw: "))
#             if amount<=account_balance:
#                 account_balance-=amount
#                 print(f"Withdrawal successful. New balance: Rs. {account_balance}")
#             else:
#                 print("Insufficient balance.")
#         elif option==2:
#             print(f"Current balance: Rs. {account_balance}")
#         elif option==3:
#             print("Thank you for visiting.")
#         else:
#             print("Invalid option selected.")
#     else:
#         print("Wrong PIN entered.")
# else:
#     print("Card is not valid.")
#==================================================================================================================

#22) Create a Python program that greets the user with the message "Welcome to the
# Magic Forest". Then, ask the user whether they want to go "north" or "south". If
# they choose "south", print "Game Over". If they choose "north", ask if they want to
# "cross the river" or "follow the path". If they choose "cross the river", print "Game
# Over". If they choose "follow the path", ask them to choose between "fairy","ogre",
# or "elf". If they choose "ogre" or "fairy", print "Game Over". If they choose "elf",
# print "You Win".

# print("Welcome to the Magic Forest")
# direction=input("Do you want to go 'north' or 'south'? ").strip().lower()
# if direction=='south':
#     print("Game Over")
# elif direction=='north':
#     choice=input("Do you want to 'cross the river' or 'follow the path'? ").strip().lower()
#     if choice=='cross the river':
#         print("Game Over")
#     elif choice=='follow the path':
#         creature=input("Choose between 'fairy', 'ogre', or 'elf': ").strip().lower()
#         if creature=='ogre' or creature=='fairy':
#             print("Game Over")
#         elif creature=='elf':
#             print("You Win")
#         else:
#             print("Invalid choice.")
#     else:
#         print("Invalid choice.")
# else:
#     print("Invalid direction.")
#==================================================================================================================

#23) Create a Python program that greets the user with the message "Welcome to the
# Haunted House". Then, ask the user whether they want to go "upstairs" or
# "downstairs". If they choose "downstairs", print "Game Over". If they choose
# "upstairs", ask if they want to "enter the room" or "stay outside". If they choose
# "enter the room", print "Game Over". If they choose "stay outside", ask them to
# choose between "ghost", "vampire", or "werewolf". If they choose "ghost" or
# "vampire", print "Game Over". If they choose "werewolf", print "You Win".

# print("Welcome to the Haunted House")
# direction=input("Do you want to go 'upstairs' or 'downstairs'? ").strip().lower()
# if direction=='downstairs':
#     print("Game Over")
# elif direction=='upstairs':
#     choice=input("Do you want to 'enter the room' or 'stay outside'? ").strip().lower()
#     if choice=='enter the room':
#         print("Game Over")
#     elif choice=='stay outside':
#         creature=input("Choose between 'ghost', 'vampire', or 'werewolf': ").strip().lower()
#         if creature=='ghost' or creature=='vampire':
#             print("Game Over")
#         elif creature=='werewolf':
#             print("You Win")
#         else:
#             print("Invalid choice.")
#     else:
#         print("Invalid choice.")
# else:
#     print("Invalid direction.")
#==================================================================================================================

