def set_answer(word):
    answer = input("enter the hidden word: ")
    print('\n'*100)
    return answer

def guess_answer(guess):
    response = ""
    for letter in range(0, len(answer)):
        if answer[letter] == guess[letter]:
            response = response + '🟩'
        elif guess[letter] in answer:
            response = response + '🟨'
        else:
            response = response + '🟥'
    return response


def set_guess():
    guess = input('guess a ' + str(len(answer)) + ' letter word: ')
    if len(guess) == len(answer):
        response = guess_answer(guess)
    else:
        while len(guess) != len(answer): #todo: can we do this without a while?
            guess = input('guess a ' + str(len(answer)) + ' letter word: ')
        response = guess_answer(guess)

    return response
    
def play(answer):
    letter_count = len(answer)
    for i in range(0, letter_count):
        guess=set_guess()
        print(guess)
        if guess == '🟩'*letter_count:
            print("You win!")
            return
    print('You lose ☹️')
        
    



if __name__ == "__main__":
    answer = set_answer("salsa")
    play(answer)