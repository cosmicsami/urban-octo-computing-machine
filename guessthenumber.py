import tkinter,random,tkinter.messagebox
bg=tkinter.Tk()
aws2=random.randint(1,15)
def button_pressed():

    guess1=int(aws.get())
    if guess1==aws2:
       tkinter.messagebox.showinfo("guess the number","you win    !!!!!!!!!!!!;")
    elif guess1<=aws2:
       tkinter.messagebox.showinfo("guess the number","your guess is lower than the number !!!!!!!!!!!!;")
    elif guess1>=aws2:
        tkinter.messagebox.showinfo("guess the number","your guess is higher than the number !!!!!!!!!!!!;")
    aws.config()
bg.config(bg="orange")
bg.geometry('1200x2000')
lab1=tkinter.Label(bg,text="enter name here:",bg="red",font=("Comic Sans MS",50,"italic"))
lab1.grid(row=1,column=1)
name=tkinter.Entry(bg)
name.grid(row=1,column=2)
ok=tkinter.Button(bg,text="ok",bg="red",font=("Comic Sans MS",50,"italic"))
ok.grid(row=1,column=3)
guess=tkinter.Label(bg,text="take a guess from 1 to 15",bg="red",font=("Comic Sans MS",50,"italic"))
guess.grid(row=3,column=1)
aws=tkinter.Entry(bg)
aws.grid(row=3,column=2)
ok2=tkinter.Button(bg,text="ok",bg="red",command=button_pressed,font=("Comic Sans MS",50,"italic"))
ok2.grid(row=3,column=3)















bg.mainloop()