#Number guessing game 
#CodeOrbit Python Internship

import random

#Allow the user to play miltiple rounds
while True:

    #Generate random numbers between 1 and 100
    number = random.randint(1,100)

    #Initialise the atempt counter
    attempts=0

    print("\nWelcome to NUMBER GUESSING GAME!")
    print("Guess a number between 1 and 100.")

    #Repeat until the correct number is guessed
    while True:
        try:
            guess = int(input("Enter your guess:"))

            #count the attempts
            attempts= attempts+1

            #check the guessed number
            if guess < number:
                print("Too low ! Try again.")
            elif guess > number:
                print("Too high ! Try again.")    
            else:
                print("Congratulations! You guessed correctly")
                print("Total attempts:",attempts)
                break
        except ValueError:
                print("Please enter a valid number!")

        #ask the user to play again 
        play__again=input("Doyou want to play again(yes/no):")
        if play__again.lower()!= "yes":
             print("Thank you for playing!")
             break       