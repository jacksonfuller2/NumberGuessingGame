import random

def guessNum(): #Accepts user input for number guess
    guess = int(input("Enter your guess: ")) #Take user input
    return guess

playGame = True #True when user is playing game
roundPlaying = True #True when a round is active
print("Welcome to the random number guessing game!") #Welcome user to the game

while playGame == True: #Continue looping while the user plays the game
    
    minNum = int(input("Enter the lower bound: ")) #Allow user to enter lower bound for random number
    maxNum = int(input("Enter the upper bound: ")) #Allow user to enter upper bound for random number
    roundPlaying = True #Start the round
    randomNum = random.randint(minNum,maxNum) #Generate a random integer between lower bound and upper bound
    print("A random number has been created from " + str(minNum) + " to " + str(maxNum) + ".") #Let the user know the number has been generated
    numGuesses = 0

    while roundPlaying == True: #Continue looping while the current round is active
        guess = guessNum() #Allow the user to guess what the number is
        numGuesses += 1
        if guess < randomNum: #If the guess is too low, let the user know
            print("Your guess is too low")
        elif guess > randomNum: #If the guess is too high, let the user know
            print("Your guess is too high")
        else: #The user guess the correct answer
            print("You guessed the correct number in " + str(numGuesses) + " attempts! It was " + str(randomNum) + ".")
            roundPlaying = False
    validInput = False #Variable to verify input is valid
    while validInput == False: #Keep requesting input until valid
        continuePlaying = int(input("Would you like to play another round? \n1. Yes\n2. No\n")) #Ask the user if they want to play again
        if continuePlaying == 1: #If input is 1 then play another round
            roundPlaying = True
            break
        elif continuePlaying == 2: #If input is 2 then stop playing and end program
            print("Thank you for playing. Have a nice day!")
            roundPlaying = False
            playGame = False
            break
        else:
            print("Invalid Input. Please enter '1' or '2'")
    
    


