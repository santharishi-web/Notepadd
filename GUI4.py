from tkinter import*
from tkinter import filedialog

root=Tk()
root.title("NS Notepad")
root.config(bg="black")

def new_file():

    text_area.delete(1.0,END)

def open_file():
    file=filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
                                                
    if file:
       with open(file,"r") as f:
            data =f.read()
            text_area.delete(1.0,END)
            text_area.insert(END,data)

def save_file():
    file=filedialog.asksaveasfilename(defaultextension=".txt",filetypes=[("Text Files","*.txt")])

    if file:
      with open(file,"w") as f:
         f.write(text_area.get(1.0,END))

def clear_text():
    text_area.delete(1.0,END)

title=Label(root,text="NS Notepad",font=("Arial",24,"bold"),bg="black",fg="cyan")
title.pack(pady=10)

button_frame=Frame(root,bg="black")

button_frame.pack(pady=10)

new_btn=Button(button_frame,text="New",font=("Arial",12,"bold"),width=10,command=new_file)

new_btn.grid(row=0,column=0,padx=5)



open_btn=Button(button_frame,text="Open",font=("Arial",12,"bold"),width=10,command=open_file)

open_btn.grid(row=0,column=1,padx=5)


    
save_btn=Button(button_frame,text="Save",font=("Arial",12,"bold"),width=10,command=save_file)

save_btn.grid(row=0,column=2,padx=5)


clear_btn=Button(button_frame,text="clear",font=("Arial",12,"bold"),width=10,command=clear_text)

clear_btn.grid(row=0,column=3,padx=5)

text_area=Text(root,font=("Arial",14),bg="#1e1e1e",fg="white",insertbackground="white")


text_area.pack(padx=20,pady=20,fill=BOTH,expand=True)   


root.mainloop()
     

     




