import random

random_number = random.randint(1, 100)
print(random_number)
max_attempts = 7

for i in range(max_attempts):
    guess_number = int(input("Please enter your guess number from 1 to 100: "))
    if guess_number == random_number:
        print('Success!')
        break
    elif i<max_attempts-1 and guess_number != random_number:
        if guess_number>random_number:
            print('Too high!')
        else:
            print('To low!')
    else:
        print('You failed, the right number was ', random_number)






