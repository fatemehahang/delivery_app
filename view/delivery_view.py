from tkinter import *
import tkinter.ttk as ttk
from tkinter.messagebox import *
from data_access.data_manage import save_order, send_order


def show_reject():
    print("Rejected")

def show_delivery():
    print("Delivered")

def order_click():
    try:
        id.get()
        product.get()
        order_datetime.get()
        status.get()
        save_order(id.get(), product.get(), order_datetime.get(), status.get())
        showinfo("Save", "Order Saved")
    except Exception as e:
        showerror("Error", f"{e}")

def send_click(daliver_datetime=None, deliver_datatime=None):
    try:
        id.get()
        product.get()
        daliver_datetime.get()
        status.get()
        send_order(id.get(), product.get(), deliver_datatime.get(), status.get())
    except Exception as e:
        showerror("Error", f"{e}")

window = Tk()
window.title("Delivery panel")
window.geometry("500x350")

id = StringVar()
Label(window, text="id").place(x=20, y=20)
Entry(window, textvariable=id).place(x=120, y=20)

product = StringVar()
Label(window, text="product").place(x=20, y=60)
Entry(window, textvariable=product).place(x=120, y=60)

order_datetime = StringVar()
Label(window, text="order_datetime").place(x=20, y=100)
Entry(window, textvariable=order_datetime).place(x=120, y=100)

status = StringVar()
Label(window, text="status").place(x=20, y=140)
ttk.Combobox(
    window,
    values=["none", "send", "delivered", "rejected"],
    width=17,
    textvariable=status,
    state="readonly").place(x=120, y=140)

deliver_datetime = StringVar()
Label(window, text="deliver_datetime").place(x=20, y=180)
Entry(window, textvariable=deliver_datetime).place(x=120, y=180)

Button(
     window,
     text="order",
     width=15,
     command=order_click).place(x=170, y=240)

Button(
    window,
    text="send",
    width=15,
    command=send_click).place(x=170, y=280)

window.mainloop()