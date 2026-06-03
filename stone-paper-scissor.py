import random
l = ['rock', 'paper', 'scissor']
comp = random.choice(l)
# h = input('enter your choics:  ')
comp_score = 0
user_score = 0

print('WELCOME TO STONE PAPER SCISSOR GAME..........   !!!!')
# print(comp)

for i in range(1,4):   
    print(i, 'ROUND')
    h = input('enter your choics:  ')
    print(comp)
    if comp == h:
        print('Match Tied')
    elif comp == 'rock':
        if h == 'paper':
            print('you won!')
            user_score += 1
        else:
            print('computer won')
            comp_score += 1
    elif comp == 'paper':
        if h == 'scissor':
            print('you won!')
            user_score += 1
        else:
            print('computer won')
            comp_score += 1
    elif comp == 'scissor':
        if h == 'rock':
            print('you won!')
            user_score += 1
        else:
            print('computer won')
            comp_score += 1      
                      
print('computer score is:',comp_score)
print('user-score is: ',user_score)
if comp_score > user_score:
    print(' Computer WON !!!')  
elif comp_score < user_score:
    print('YOU WON the match!!!')    
else:
    print('tied')    

    


print('game over')
