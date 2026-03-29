import random
import re
from tkinter import *
def generate_password():
        letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
        nr_letters=int(entry1.get())
        nr_numbers=int(entry2.get())
        nr_symbols=int(entry3.get())
        
        password_list=[]
        for char in range(0,nr_letters):
            password_list.append(random.choice(letters))
        for char in range(0,nr_symbols):
            password_list.append(random.choice(symbols))
        for char in range(0,nr_numbers):
            password_list.append(random.choice(numbers))
        
        random.shuffle(password_list)
        password=""
        for char in password_list:
            password+=char
        final_password=password
        result_label.config(text=password)
        
        def check_strength(password):
            score=0
            if len(password)>=8:
                score+=1
            if re.search("[a-z]",password):
                score+=1
            if re.search("[A-Z]",password):
                score+=1
            if re.search("[0-9]",password):
                score+=1
            if re.search("[!#$%&()*+]",password):
                score+=1
            if score<=2:
                return "Weak❌"
            if score==3 or score==4:
                return "Medium⚠️"
            else:
                return "Strong✅"
        strength=check_strength(password)
        strength_label.config(text="Strength: "+strength)

        


window=Tk()
window.geometry("600x600")
window.resizable(False,False)
label1=Label(window,text="How many letters would you like in your password?",font=('Arial',10,'bold'),fg='black')
label1.pack()
entry1=Entry(window)
entry1.pack(pady=5)
label2=Label(window,text="How many numbers would you like in your password",font=('Arial',10,'bold'),fg='black')
label2.pack()
entry2=Entry(window)
entry2.pack()
label3=Label(window,text="How many symbols would you like to have in your password",font=('Arial',10,'bold'),fg='black')
label3.pack()
entry3=Entry(window)
entry3.pack()
button=Button(window,text="Generate Password",command=generate_password)
button.pack()
result_label=Label(window)
result_label.pack()
strength_label=Label(window)
strength_label.pack()
window.mainloop()
