import random

chances = 5
high = 20
low = 1
computer_guess = random.randint(1, 20)



print('''========Welcome to Mind Reading Game!========
I will try to guess the number you are thinking of between 1 to 20.
You have to tell me if my guess is 'high', 'low' or 'correct'.\n''')



def asking():
    return input(f"IS your number {computer_guess}?:")


while chances > 0:
    feedback = asking()

    if feedback == "correct":
        print("Yay! I guessed your number 😄.")
        break
    elif feedback == "high":
        chances -= 1
        high = computer_guess - 1
    elif feedback == "low":
        chances -= 1
        low = computer_guess + 1       

    computer_guess = random.randint(low, high)

else:
    print("I couldn't guess your number. Better luck next time!")



input("Press Enter to exit.") 