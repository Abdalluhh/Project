from tkinter import *
import webbrowser

myframe = Tk()
myframe.title("Coffee Shop System")
myframe.geometry("400x500")

def open_menu_link():
    webbrowser.open("https://www.google.com/search?q=Coffee+Menu")

def place_order():
    customer_name = entry_name.get()
    order_item = entry_order.get()
    
    print(f"New Order -> Name: {customer_name}, Item: {order_item}")

header_label = Label(myframe, text=" Coffee Shop ", font="Helvatica 18 bold")
header_label.pack(pady=20)

lbl_name = Label(myframe, text="Customer Name:", font="Helvatica 10 bold")
lbl_name.pack()

entry_name = Entry(myframe, width=30)
entry_name.pack(pady=5, ipady=3)

lbl_order = Label(myframe, text="Your Order:", font="Helvatica 10 bold")
lbl_order.pack()

entry_order = Entry(myframe, width=30)
entry_order.pack(pady=5, ipady=3)

btn_order = Button(
    myframe, 
    text="Place Order", 
    font="Helvatica 12 bold", 
    command=place_order
)
btn_order.pack(pady=15, ipadx=20)

btn_menu = Button(
    myframe, 
    text="See Menu Online", 
    font="Helvatica 10 bold", 
    command=open_menu_link
)
btn_menu.pack(pady=5)

btn_exit = Button(
    myframe, 
    text="Exit App", 
    font="Helvatica 12 bold", 
    command=exit
)
btn_exit.pack(side=BOTTOM, fill=X)

myframe.mainloop()