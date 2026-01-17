#Purpose : to create a two player text based game
#Author: Paige Turcsanyi
#Date: Sept 10, 2024


    # Setup the initial environment
while True:
    
    import random
    import time
    from time import sleep

    # a dictionary of dice - a data structure to make the game pretty
    dice = { 1 : "⚀",
             2 : "⚁",
             3 : "⚂",
             4 : "⚃",
             5 : "⚄",
             6 : "⚅"
             }

    die = random.randint(1,6)  # to generate a random die from 1 to 6
    play = True                # Main Game Loop Flag - assume true
    answer = "NA"              # user input stored to play game
    again = "NA"               # user input stored to play again
    humanBank = 0              # memory requirements for two players
    humanScore = 0
    computerBank = 0
    computerScore = 0
    play_again = False         # Flag to close play again loop inside gameplay loop

    # Welcome Screen - human instructions
    print("""\
       ___                       __   ___ _      
      / __|__ _ _ __  ___   ___ / _| | _ (_)__ _ 
     | (_ / _` | '  \/ -_) / _ \  _| |  _/ / _` |
      \___\__,_|_|_|_\___| \___/_|   |_| |_\__, |
                                           |___/ """) ; sleep (1.0)
    # Print the game instructions here

    print ("Welcome players") ; sleep(2.0)
    print ("This is Game of Pig") ; sleep (2.0)
    print ("Rules:") ; sleep (1.0)
    print ("1: You and the computer take turns to roll a die:") ; sleep (1.0)
    print ("""2: On each turn you may either:
        a. Roll the die: If you roll a 1, you lose all points accumulated in that turn, and the turn ends."
        b. Hold: bank your points from that turn, adding them to your total score.""") ; sleep (4.0)
    print ("3. The first player to reach 100 points in their bank wins the game.") ; sleep (1.0)


    # GAME LOOP
    while True:
        while play == True:
            # HUMAN PLAYER GOES FIRST - PLACE CODE HERE
            humanScore = 0     # initial value at the start of each turn
            die = 0            # impossible die value to enter player turn loop
            # a. you will need a turn loop for the human player
            
            #Human loop:
            while True:
                answer = input("(r)oll or (h)old? ").lower()
                if answer== 'r':
                # print the roll of the die
                    die = random.randint(1,6)
                    print("you rolled {0}".format(dice.get(die)))
                    
                    if die == 1: #when user rolls a 1, turn score resets and turn is finished.
                        humanScore = 0 #
                        print ("Oh no! Your turn is now over.")
                        break #Ending the Turn
                    
                    else: #anything other than 1, gets banked.
                        humanScore += die # Updated human score
                        print ("Your current turn score is :" , humanScore)
                    
                elif answer== 'h':
                 # c. AFTER LOOP: update humanBank
                    humanBank += humanScore 
                    print ("You are banking your points.") ; sleep (0.5)
                    break #Ending the turn
                   
                
                else:
                 print ("Please input either 'r' or 'h'")
            
            print ("Your total score now is:", humanBank) #outputting the Player's current score at the end of their turn.
            #Check if the human won:
            if humanBank > 99:
                print("Congratualations, you have won the game!")
                play_again = True #allows to enter the play again loop
                play = False #Prevents it from looping the game over again
                break #closes the loop, allowing it to find the play again loop
                
            
            #Computer loop:
            computerScore = 0
            while True:
                #First strategy: If computer is behind, it 'chases' the human.
                if computerBank < humanBank:
                    if computerScore < 20: #if the turn score is a low value, keep rolling.
                        die = random.randint(1,6)
                        print("The computer rolled {0}".format(dice.get(die))) ; sleep (0.5)
                        if die == 1:
                            print("Oops! The computer rolled a 1 and lost all of it's points.") ; sleep (0.5)
                            computerScore = 0 #resetting turn score
                            break #Ending the turn
                        else: 
                            computerScore += die #Updated computer score
                    else: #If the turn score is higher, hold and bank points
                        computerBank += computerScore
                        print("The computer is banking it's points") ; sleep (0.5)
                        break
                 
                #Strategies for when computer is ahead:
                else:
                    #When computer is ahead of human, but close to 100, it will not hold on it's turns.
                    if computerBank > 85:
                        die = random.randint(1,6)
                        print("The computer rolled {0}".format(dice.get(die))) ; sleep (0.5)
                        if die == 1:
                            print("Oops! The computer rolled a 1 and lost all of it's points.") ; sleep (0.5)
                            computerScore = 0 #resetting turn score
                            break #Ending the turn
                        #When the score surpasses 99, winning the game:
                        elif computerScore + computerBank >99:
                            computerScore += die
                            computerBank += computerScore
                            break #ends the loop, thereby allowing the program to check that the score is above 100 and ending the game.
                        else:
                            computerScore += die #Updated computer score
                        
                    #When computer is ahead, but below 85, it will play conservatively.
                    else: 
                        if computerScore < 10: #Now it continues to roll under a lower number, meaning on average less rolls.
                            die = random.randint(1,6)
                            print("The computer rolled {0}".format(dice.get(die))) ; sleep (0.5)
                            if die == 1:
                                print("Oops! The computer rolled a 1 and lost all of it's points.") ; sleep (0.5)
                                computerScore = 0 #resetting turn score
                                break #Ending the turn
                            else:
                                computerScore += die #Updated computer score
                        else: #if the current turn score is above 10, it will hold.
                            computerBank += computerScore
                            print("The computer is banking it's points") ; sleep (0.5)
                            break #Ending the turn
                    
            print("The computer's total score is:", computerBank) ; sleep (0.5)
        
            #Check if the computer won:
            if computerBank > 99:
                print("""\
                     ___                   ___              
                    / __|__ _ _ __  ___   / _ \__ _____ _ _ 
                   | (_ / _` | '  \/ -_) | (_) \ V / -_) '_|
                    \___\__,_|_|_|_\___|  \___/ \_/\___|_|  """)
                play_again = True #allows to enter the play again loop
                play = False #Prevents it from looping the game over again
                break #closes the loop, allowing it to find the play again loop
                
              # Ask to Play Again
        while play_again == True:
            again = input("Do you want to play again? (yes/no): ").lower()  # Corrected .lower() usage
            if again == "yes":
                play_again = False #Resetting both flags and preventing it from looping into play again
                play = True #Allows the program to return to the main game loop
                break #Sending back to the main loop
            elif again == "no":
                print("Thanks for playing!")
                quit()  # Exits the program completely
            else:
                print("Please input only either 'yes' or 'no'")
            again = input("Do you want to play again? (yes/no): ").lower()
            #asking again, and will loop back around for another answer
