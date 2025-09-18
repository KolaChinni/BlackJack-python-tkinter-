
#importing libraries

import random
import tkinter as tk
from PIL import Image,ImageTk
import os


cards=[2,3,4,5,6,7,8,9,10,'J','Q','K','A']
suits=['C','D','H','S']
#empty lists to store user and computer cards
cardp=[]
computer_list=[]
user_cards=[]
computer_cards=[]
class GUI:
    def __init__(self):
        root=tk.Tk()
        #setting the UI size
        root.geometry('1000x800')
        #window title
        root.title('KVSP-BlackJack')
        self.start_interface(root)
        #loading images
        self.card_images={}
        self.load_images()#loading the images to display


        root.mainloop()
    def back_to_main(self,root):
        global cardp,user_cards,computer_cards,computer_list
        cardp=[]
        user_cards=[]
        computer_cards=[]
        computer_list=[]
        for widget in root.winfo_children():
            widget.destroy()
        self.start_interface(root)
        
    def start_game(self,root):
        for widget in root.winfo_children():
            widget.destroy()
        root.configure(bg='#006400')
        root.geometry('1000x800')
        back_button=tk.Button(root,text='← Back',fg='white',bg='darkgreen',command=lambda : self.back_to_main(root))
        back_button.place(x=10,y=10)
    #Dealer Container
        self.dealer_frame=tk.LabelFrame(root,text='Dealer',fg='white',bg='#228B22',font=('Arial',20,'bold'),padx=100,pady=30)
        self.dealer_frame.pack(pady=(80,0))
        card1=self.card_images['2H']
        #tk.Label(self.dealer_frame,image=card1).grid(row=0,column=0,padx=0)
        self.player_frame=tk.LabelFrame(root,text="Player's",fg='white',bg='#2E8B57',font=('Arial',20,'bold'),padx=100,pady=30)
        self.player_frame.pack(pady=(80,0))
        self.initiate_cards(computer_cards,computer_list,self.dealer_frame,False)
        self.initiate_cards(computer_cards,computer_list,self.dealer_frame,True)
        self.initiate_cards(user_cards,cardp,self.player_frame,False)
        self.initiate_cards(user_cards,cardp,self.player_frame,False)
        #tk.Label(self.player_frame,image=card1).grid(row=0,column=0,padx=0)
        self.hit_stand_frame=tk.LabelFrame(root,bg='green')
        self.hit_stand_frame.pack(pady=(20,0))
        self.hit_button=tk.Button(self.hit_stand_frame,text='Hit',fg='black',bg='#FFD700',width=10,height=2,font=('Arial',20,'bold'),command=lambda:self.hit(root,user_cards,cardp))
        self.hit_button.grid(row=0,column=0,padx=50,pady=0,sticky='w')
        self.stand_button=tk.Button(self.hit_stand_frame,text='stand',fg='black',bg='#FFD700',width=10,height=2,font=('Arial',20,'bold'),command=lambda:self.stand(root))
        self.stand_button.grid(row=0,column=1,padx=50,pady=0)
#setting window background to blac
    def start_interface(self,root):
        root.configure(bg='#006400')
        #adding logo of BlackJack
        pil_image=Image.open('logo.jpg')
        self.tkimage=ImageTk.PhotoImage(pil_image)
        image_label=tk.Label(root,image=self.tkimage)
        image_label.pack(pady=(100,0))
        # label of the screen(Welcome to Balck JAck Game)
        label=tk.Label(root,text="Welcome to BlackJack Game",fg="#FFD700",bg='#8B0000',font=('Brush Script MT',50,'bold'))
        label.pack(pady=(50,30))
        #Adding button(play game,how to play,creator)
        button_style = {
                        "fg": "white",           # white text
                        "bg": "#B22222",         # firebrick red button
                        "activebackground": "#FF4500",  # orange-red glow when pressed
                        "activeforeground": "white",
                        "relief": "raised",
                        "bd": 4,
                        "font": ('Arial', 20, 'bold'),
                        "width": 15,
                        "height": 2
                        }
        #adding buttons
        button1=tk.Button(root,text="Start Game",**button_style,command=lambda : self.start_game(root))
        button1.pack(pady=10)
        button2=tk.Button(root,text="How to Play",command=self.how_to_play)
        button2.pack(pady=10)
        button3=tk.Button(root,text="  Creator  ",command=self.creator)
        button3.pack(pady=10)
    #loading the images to a dictionary for easy access
    def load_images(self):
        for i in cards:
            for j in suits:
                filename=f'DECK\{str(i)}{j}.png'
                if os.path.exists(filename):
                    image=Image.open(filename).resize((100,150))
                    self.card_images[str(i)+j]=ImageTk.PhotoImage(image)
            back_image=Image.open(r'DECK\backred.png').resize((100,150))
            self.card_images['backred']=ImageTk.PhotoImage(back_image)
    def hit(self,root,card,counts):
        global cardp,user_cards,computer_list,computer_cards
        x=random.choice(cards)
        y=random.choice(suits)
        image=self.card_images[str(x)+y]
        col=len(card)+1
        label=tk.Label(self.player_frame,image=image)
        label.image=image
        label.grid(row=0,column=col,padx=0,pady=0)
        card.append(str(x)+y)
        if x=='A':
            counts.append(11)
        elif x in ['J','Q','K']:
            counts.append(10)
        else:
            counts.append(x)
        score=self.compute_score(counts)
        if score==21 or score>21:
            self.end_game(root)
            if score==21:
                label=tk.Label(root,text='BlackJack!! You win 🎉',fg='black',bg='#FFD700',font=('Arial',30,'italic'))
                label.pack(pady=(50,0))
                
            elif score>21:
                label=tk.Label(root,text='Bust!! You Lose 😢',fg='black',bg='#FFD700',font=('Arial',30,'italic'))
                label.pack(pady=(50,0))

            user_score,computer_score=self.compute_score(cardp),self.compute_score(computer_list)
            play_again_button=tk.Button(root,text='Play again',fg='black',bg='white',font='Arial',command=lambda:self.play_again(root))
            play_again_button.pack(pady=(50,0)) 
            frame1=tk.LabelFrame(root,text="Dealer's Cards",fg='white',bg='#2E8B57',font=('Arial',20,'bold'),padx=80,pady=30)
            frame1.pack(pady=(20,0))
            frame2=tk.LabelFrame(root,text="Your Cards",fg='white',bg='#2E8B57',font=('Arial',20,'bold'),padx=80,pady=30)
            frame2.pack(pady=(20,0))
            self.display_card(frame1,computer_cards)
            self.display_card(frame2,user_cards)
            scores=tk.Label(root,text=f'Your score : {user_score} | Dealer score : {computer_score}',fg='black',bg='#FFD700',font=('Arial',20,'bold'))
            scores.pack(pady=20)

    def dealer(self,card,counts):
        user_score=self.compute_score(cardp)
        computer_score=self.compute_score(counts)
        while computer_score<17:#blackJack rule dealer hits unitl >=17
            x=random.choice(cards)
            y=random.choice(suits)
            computer_cards.append(str(x)+y)
            if isinstance(x,int):
                computer_list.append(x)
            elif x=='A':
                computer_list.append(11)
            elif x in ['J','Q','K']:
                computer_list.append(10)
            computer_score=self.compute_score(computer_list)
    def display_card(self,frame,card):
        for i,val in enumerate(card):
            image=self.card_images[val]
            label=tk.Label(frame,image=image)
            label.image=image
            label.grid(row=0,column=i,padx=0,pady=0)
    def stand(self,root):
            global cardp,user_cards,computer_list,computer_cards
            self.dealer(computer_cards,computer_list)
            computer_score=self.compute_score(computer_list)
            user_score=self.compute_score(cardp)
            self.end_game(root)
            if computer_score==21 and user_score!=21:
                result_text='Blackjack! Dealer wins 🃏'
            elif user_score==computer_score:
                result_text="Push! It's a draw 🤝"
            elif computer_score>21:
                result_text='Dealer busts! You win 🎉'
            elif computer_score<user_score:
                result_text='You win 🎉'
            else:
                result_text='Dealer wins 🃏'
            user_score,computer_score=self.compute_score(cardp),self.compute_score(computer_list)
            label=tk.Label(root,text=f'{result_text} ',fg='black',bg='#FFD700',font=('Arial',30,'italic'))
            label.pack(pady=(50,0))
            play_again_button=tk.Button(root,text='Play again',fg='black',bg='white',font='Arial',command=lambda:self.play_again(root))
            play_again_button.pack(pady=(50,0)) 
            frame1=tk.LabelFrame(root,text="Dealer's Cards",bg='lightgreen',padx=80,pady=30)
            frame1.pack(pady=(20,0))
            frame2=tk.LabelFrame(root,text="Your Cards",bg='lightgreen',padx=80,pady=30)
            frame2.pack(pady=(20,0))
            self.display_card(frame1,computer_cards)
            self.display_card(frame2,user_cards)
            scores=tk.Label(root,text=f'Your score : {user_score} | Dealer score : {computer_score}',fg='black',bg='#FFD700',font=('Arial',20,'bold'))
            scores.pack(pady=20)

    def play_again(self,root):
        #for every new game set all lists to empty ,if not the old cards will not be removed
        global cardp,user_cards,computer_cards,computer_list
        cardp=[]
        user_cards=[]
        computer_cards=[]
        computer_list=[]
        self.start_game(root)

    def compute_score(self,card):
        x=sum(card)#sum() function used to find the sum of elements in a list
        while x>21 and 11 in card:
            ace_index=card.index(11)
            card[ace_index]=1
            x=sum(card)
        return x
    def draw(self,card,counts):
        x=random.choice(cards)
        card.append(x)
        if x=='A':
            counts.append(11)
        elif x in ['J','Q','K']:
            counts.append(10)
        else:
            counts.append(x)
    def end_game(self,root):
        for widget in root.winfo_children():
            widget.destroy()
        root.configure(bg='green')
        root.geometry('1000x800')
        back_button=tk.Button(root,text='← Back',fg='white',bg='darkgreen',command=lambda : self.back_to_main(root))
        back_button.place(x=10,y=10)
    def initiate_cards(self,card,counts,frame,back):
        x=random.choice(cards)
        y=random.choice(suits)
        card.append(str(x)+y)
        if isinstance(x,int):
            counts.append(x)
        elif x=='A':
            counts.append(11)
        elif x in ['J','Q','K']:
            counts.append(10)
        s=str(x)+y
        self.insert(s,counts,frame,back)
    def insert(self,s,counts,frame,back):
        col=len(counts)
        if not back:
            image=self.card_images[s]
        else:
            image=self.card_images['backred']
        label=tk.Label(frame,image=image)
        label.image=image
        label.grid(row=0,column=col,padx=0,pady=0)
    def how_to_play(self):
        top=tk.Toplevel()
        top.title('How to play')
        top.geometry('600x500')
        top.configure(bg='#8B0000')
        title=tk.Label(top,text='How to Play BlackJack',fg='#FFD700',bg='#8B0000',font=('Brush Script MT', 30, 'bold'))
        title.pack(pady=20)
        instructions = """
                        1. The goal is to get as close to 21 as possible without going over.
                        2. Face cards (J, Q, K) are worth 10. Aces are 1 or 11.
                        3. Click 'Hit' to draw another card.
                        4. Click 'Stand' to keep your current hand.
                        5. Dealer must draw until reaching at least 17.
                        6. If your hand exceeds 21, you bust and lose.
                        7. If you reach 21, you win immediately!
                        """
        text=tk.Label(top,text=instructions,fg='white',bg='#8B0000',font=('Arial',16),justify='left')
        text.pack(padx=20,pady=10)
        close_button=tk.Button(top,text='Close',fg='white',bg='#B22222',command=top.destroy)
        close_button.pack(pady=20)
    def creator(self):
        top=tk.Toplevel()
        top.title('Creator')
        top.geometry('600x500')
        top.configure(bg='#8B0000')
        title=tk.Label(top,text='Created by',fg='white',bg='#8B0000',font=('Arial',20,'bold'))
        title.pack(pady=(150,0))
        name=tk.Label(top,text='VENKATA SAI PUTRAYYA KOLA',fg='white',bg='#8B0000',font=('Arial',20,'bold'))
        name.pack(pady=30)
        close_button=tk.Button(top,text='Close',fg='white',bg='#B22222',command=top.destroy)
        close_button.pack(pady=20)

GUI()

