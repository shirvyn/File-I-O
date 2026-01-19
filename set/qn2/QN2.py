'''The game() function in a program lets al user play a game and returns the score as an
integer. You need to read a file 'Hi-score.txt' which is either blank or contains the
previous Hi-score. You need to write a program to update the Hi-score whenever the
game() function breaks the Hi-score.'''

import random

def game():
    score = random.randint(0,99)
    #fetching the highscore
    with open("highscore.txt","r") as f:
        hiscore = f.read()
        if(hiscore != ""):
            hiscore = int(hiscore)
        else:
            hiscore = 0
    #writing the highscore in the file
    with open("highscore.txt","w") as f:
        if(score>hiscore):
            f.write(str(score))
    print(f"Your score is {score}")
    return score

game()