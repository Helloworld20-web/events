from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("VIRUSES!")
window.geometry("800x600")

def messageboxed():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

def fixproblem():
    messagebox.askquestion("Fix Problem?", "Do you want to remove virus?")

buttoned = Button(window, text="Scan for Virus", command=messageboxed)
buttoned.pack()

buttoned2 = Button(window, text="Fix problems???", command=fixproblem)
buttoned2.pack()

window.mainloop()