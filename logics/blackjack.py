import random

cards=[2,3,4,5,6,7,8,9,10,'J','Q','K','A']
suits=['C','D','H','S']
#empty lists to store user and computer cards
cardp=[]
computer_list=[]
user_cards=[]
computer_cards=[]



def initiate_cards(card,counts):
    for i in range(2):
        x=random.choice(cards)
        card.append(x)
        if x=='A':
            counts.append(11)
            continue
        if x in ['J','Q','K']:
            counts.append(10)
            continue
        counts.append(x)
def hit(card,counts):
    x=random.choice(cards)
    card.append(x)
    if x=='A':
        counts.append(11)
    elif x in ['J','Q','K']:
        counts.append(10)
    else:
        counts.append(x)

    

def game():
    initiate_cards(user_cards,cardp)
    initiate_cards(computer_cards,computer_list)
    computer_score=score(computer_list)
    user_score=score(cardp)
    if user_score==21:
        print('Black Jack!! You Won')
        return
    elif computer_score==21:
        print('Computer got BlackJack')
        print('Computer Won')
        return
    elif user_score==computer_score:
        print("It's a draw")
    else:
        pass
    print("your cards are:",user_cards,"and current score=",user_score)
    print("computers first card is",computer_cards[0])
    continu=True
    while continu:
        stop=input("do you want to pick another card?Type 'yes' or 'no'").lower()
        if stop=='yes':
            hit(user_cards,cardp)
            user_score=score(cardp)
            if user_score==21:
                print("Balck jack!!",cardp)
                print('Congratulation!! You won')
                break
            print("your cards are:",user_cards,"and current score=",user_score)
            if user_score>21:
                print("Game Over!!,computer has least hand",sum(computer_list))
                break
        elif stop=='no':
            computer()
            continu=False
        
def computer():
    user_score=score(cardp)
    computer_score=score(computer_list)
    while computer_score<17:#blackJack rule dealer hits unitl >=17
        hit(computer_cards,computer_list)
        computer_score=score(computer_list)
    if computer_score==21:
        print("Black Jack!!")
    elif user_score==computer_score:
        print("it's a draw")
    elif computer_score>user_score and computer_score<=21:
        print("computer final cards are",computer_cards,"computer score is ",computer_score,"\ncomputer won the game!!!")
    elif computer_score>21:
        print(f"computer final cards are {computer_cards} ,\ncomputer score is {computer_score},computer lost the game!!")
                   
def score(card):
    x=sum(card)#sum() function used to find the sum of elements in a list
    while x>21 and 11 in card:
        ace_index=card.index(11)
        card[ace_index]=1
        x=sum(card)
    return x

game()