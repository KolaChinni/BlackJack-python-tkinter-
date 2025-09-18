import tkinter as tk
from PIL import Image,ImageTk



def start_game():
    for widget in root.winfo_children():
        widget.destroy()
    root.configure(bg='green')
    #Dealer Container
    dealer_frame=tk.LabelFrame(root,text='Dealer',bg='lightgreen',padx=100,pady=80)
root=tk.Tk()
#setting the UI size
root.geometry('1000x800')
#window title
root.title('KVSP-BlackJack')
#setting window background to black
root.configure(bg='#228B22')
#adding logo of BlackJack
pil_image=Image.open('logo.jpg')
tkimage=ImageTk.PhotoImage(pil_image)
image_label=tk.Label(root,image=tkimage)
image_label.pack(pady=(100,0))
# label of the screen(Welcome to Balck JAck Game)
label=tk.Label(root,text="Welcome to BlackJack Game",fg="#FF6347",bg='#228B22',font=('Brush Script MT',50))
label.pack(pady=(50,30))
#Adding button(play game,how to play,creator)
button1=tk.Button(root,text="Start Game",fg='black',bg='white',font=('Arial',20),command=start_game)
button1.pack(pady=10)
button2=tk.Button(root,text="How to Play",fg='black',bg='white',font=('Arial',20))
button2.pack(pady=10)
button3=tk.Button(root,text="  Creator  ",fg='black',bg='white',font=('Arial',20))
button3.pack(pady=10)


root.mainloop()