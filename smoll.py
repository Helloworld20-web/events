from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Events")
window.geometry("800x600")

def calculate(convert=0):
    try:
        inches = float(entry_inches.get())
        to_centimeters = inches * 2.54
        to_meters = inches * 0.0254
        to_decameters = inches * 0.00254
        to_hectometers = inches * 0.000254
        to_megameters = inches * 0.000000025400
        to_gigmeters = inches * 0.000000000025400
        to_petameters = inches * 0.000000000000000025400
        to_yottameters = inches * 0.000000000000000000000000025400
        to_quettameters = inches * 0.0000000000000000000000000000000254
        
        if convert == 0:
            output_label.config(text=f"Your inches: {inches} to Centimeters is: {to_centimeters:.2f} cm")

        elif convert == 1:
            output_label.config(text=f"Your inches: {inches} to Meters is: {to_meters:.2f} m")

        elif convert == 2:
            output_label.config(text=f"Your inches: {inches} to Decameters is: {to_decameters:.2f} Dm")

        elif convert == 3:
            output_label.config(text=f"Your inches: {inches} to Hectometers is: {to_hectometers:.2f} Hm")
        
        elif convert == 4:
            output_label.config(text=f"Your inches: {inches} to Megameters is: {to_megameters:.2f} Mm")

        elif convert == 5:
            output_label.config(text=f"Your inches: {inches} to Gigameters is: {to_gigmeters:.2f} Gm")
            
        elif convert == 6:
            output_label.config(text=f"Your inches: {inches} to Petameters is: {to_petameters:.2f} Pm")

        elif convert == 7:
            output_label.config(text=f"Your inches: {inches} to Yottameters is: {to_yottameters:.2f} Ym")
        
        elif convert == 8:
            output_label.config(text=f"Your inches: {inches} to Quettameters is: {to_quettameters:.2f} Qm")
    
    except ValueError:
        messagebox.showerror("Error!", "The value was not a number")

title_label = Label(window ,text="Inches to All Meters Converter", relief=SUNKEN, fg="black", font=("Arial", 12)).pack()

enter_label = Label(window ,text="Enter length (Inches):", fg="black", font=("Arial", 12, "bold")).place(y= 50,x=180)

entry_inches = Entry(window, fg="grey")
entry_inches.place(y= 53,x=350)

calculate_button = Button(window ,text="Convert to Centimeters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(0))
calculate_button.place(y= 80,x=310)

calculate_button_1 = Button(window ,text="Convert to Meters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(1))
calculate_button_1.place(y= 120,x=310)

calculate_button_2 = Button(window ,text="Convert to Decameters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(2))
calculate_button_2.place(y= 160,x=310)

calculate_button_3 = Button(window ,text="Convert to Hectometers",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(3))
calculate_button_3.place(y= 200,x=310)

calculate_button_3 = Button(window ,text="Convert to Megameters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(4))
calculate_button_3.place(y= 240,x=310)

calculate_button_4 = Button(window ,text="Convert to Gigameters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(5))
calculate_button_4.place(y= 280,x=310)

calculate_button_5 = Button(window ,text="Convert to Petameters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(6))
calculate_button_5.place(y= 320,x=310)

calculate_button_6 = Button(window ,text="Convert to Yottameters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(7))
calculate_button_6.place(y= 320,x=310)

calculate_button_7 = Button(window ,text="Convert to Quettameters",bg="orange", fg="black", font=("Arial", 12, "bold"), command= lambda: calculate(8))
calculate_button_7.place(y= 360,x=310)

output_label = Label(window ,text="", bg="grey",fg="black", font=("Arial", 12))
output_label.place(y= 400,x=310)

window.mainloop()