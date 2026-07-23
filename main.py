import random
to_guess = random.randint(1,100)
moves = 1

def exact(moves):
    if moves > 5:
        print(f'Hmm!!! You guessed it in {moves} moves')
    else:
        print(f'Woah!! You gussed it in {moves} moves')

def smaller(moves):
    if abs(to_guess - guessed) > 20:
        print(f'Toooo far !! Try something bigger')
    elif 10 < abs(to_guess - guessed):
        print(f'Still far ! Try for a bit bigger one')
    elif abs(to_guess - guessed) < 10:
        print(f'Too close !! try for a littile bigger value !')    
    
def bigger(moves):
    if abs(to_guess - guessed) > 20:
            print(f'Toooo far !! Try something smaller')
    elif 10 < abs(to_guess - guessed):
            print(f'Still far ! Try for a bit smaller one')
    elif abs(to_guess - guessed) < 10:
            print(f'Too close !! try for a littile smaller value !')    
    

while True:
    if moves > 5:
        if(to_guess % 2) == 0:
            print(f'Hint :: The number is even !!!!')
        else:
            print(f'Hint :: THe number is odd !!!')
    guessed = int(input("Guess a number between 1 to 100: "))
    if guessed == to_guess:
        exact(moves)
        break
    elif guessed < to_guess:
        smaller(moves)
    elif guessed > to_guess:
        bigger(moves)
    moves += 1