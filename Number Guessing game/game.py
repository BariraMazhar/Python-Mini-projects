import random 
import time

def timer(func):
    def wrapper(*args, **kwargs):
        Start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"You finished game in {end_time - Start_time: .2f} seconds")
        return result
    return wrapper


@timer
def Number_guessing_game():
    number = random.randint(1, 20) * 5
    attempts = 0
    guesses = []
    
    print("Welcome to Number Guessing game 🎲 !")
    print("Guess the number between 1 and 100   (Hint: number is a divisible of 5)")
    
    while(True):
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            guesses.append(guess)
            
            if(guess < number ):
                print("Too Low ! Try Again.")
            elif(guess > number):
                print("Too High ! Try Again.")
            else:
                print(f"✅ Correct! The number was {number}.")            
                print(f"you guessed it in {attempts} attempts.")            
                print(f"your guesses are : {guesses}.")     
                break
        except ValueError:
                print("⚠️ Please enter a valid number.")


Number_guessing_game()