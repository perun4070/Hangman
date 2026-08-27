import random

guess_list = ['python', 'java', 'swift', 'javascript']
won = 0
lost = 0
attempts = 8


while True:
    print(f'''H A N G M A N # {attempts} attempts\n''')
    choice = input('Type "play" to play the game, "results" to show the scoreboard, and "exit" to quit:')

    if choice == 'play':
        guessed = set()
        answer = random.choice(guess_list)
        hint = len(answer) * '-'

        while attempts:
            print(hint)
            letter = input(f'\nInput a letter:')
            if len(letter) != 1:
                print('Please, input a single letter.')
            elif not letter.islower():
                print('Please, enter a lowercase letter from the English alphabet.')
            elif letter in guessed:
                print("You've already guessed this letter.")
            elif letter not in answer:
                print(f"That letter doesn't appear in the word. # {attempts} attempts")
                attempts -= 1
            elif letter in hint:
                print(f'No improvements. # {attempts} attempts')
                attempts -= 1
            elif letter in answer:
                hint = ''.join([x if letter == x or x in hint else '-' for x in answer])

            guessed.add(letter)

            if '-' not in hint:
                print(f'\n{hint}')
                print(f'You survived!\nYou guessed the word {answer}!')
                won += 1
                attempts = 8
                break

            if not attempts:
                print("You lost!")
                lost += 1
                attempts = 8
                break

    elif choice == 'results':
        print(f'You won: {won} times.')
        print(f'You lost: {lost} times.')

    elif choice == 'exit':
        break



