# This is a program where the user will try to guess a random number that changes every time
import random

rand_num = random.randint(1, 5)
user_num = int(input('Guess a number from 1 to 5: '))

if user_num == rand_num:
    print('You guessed the number!')

else:
    print(f'You did not guess it. The secret number was {rand_num}')

# Keep the window open
input()