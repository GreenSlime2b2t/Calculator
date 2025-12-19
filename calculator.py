import tkinter as tk
import keyboard
import threading
import time
import sys


root = tk.Tk()
root.geometry("600x600")
root.title("Calculator")
background_b = "white"
foreground_b = "black"
print("Running calculator")
was_pressed = False


def main():
    global size,nus,operation,result,background_b,foreground_b, key1
    root.config(bg=background_b)
    size = 0
    result = 0
    operation = None
    nus = ""
    for i in range(5):
        root.rowconfigure(i, weight=1)
    for j in range(4):
        root.columnconfigure(j, weight=1)
    settings_img = tk.PhotoImage(file="settings.png").subsample(17, 17)
    settings_btn = tk.Button(
        root,
        image=settings_img,
        command=lambda: settings(),
        borderwidth=0,
        height=50,
        width=50,

    )

    settings_btn.grid(row=0,column=5,sticky="nsew")

    display = tk.Label(
        root,
        text="0",
        font=("Arial", 32),
        anchor="e",
        padx=20,
        bg=background_b,
        fg=foreground_b
        
    )
    display.grid(row=0, column=0, columnspan=4, sticky="nsew")
    display1 = tk.Label(
        root,
        text="0",
        font=("Arial", 32),
        anchor="e",
        padx=20,
        fg="grey",
        bg=background_b
    )
    x_pos = -120 + len(str(result)) * 15
    print(result)
    display1.place(x=x_pos, y=35, width=200, height=50)


    def update_display1(text):
        global result
        x_pos = -120 + len(str(result)) * 15
        display1.config(text=text)
        display1.place(x=x_pos, y=35, width=200, height=50)
        print(result)
    pressed_keys = set()  
    key1 = ""
    keys = []
    def listen():
        global key
        while True:
            event = keyboard.read_event()  

            if event.event_type == "down" and event.name not in pressed_keys:
                key1 = event.name
                typed_keys(key1)
                print(f"You pressed {key1}")
                pressed_keys.add(event.name)
                keys.append(key1)
                
            elif event.event_type == "up" and event.name in pressed_keys:
                pressed_keys.remove(event.name)  
    t = threading.Thread(target=listen, daemon=True)
    t.start()

    def update_display(text):
        display.config(text=text)
    def settings():
        global return_m_img,size, background_b,foreground_b
        size = 45
        for widget in root.winfo_children():
            widget.destroy()
        return_m_img = tk.PhotoImage(file="return.png").subsample(10,10)
        return_m = tk.Button(
        root,
        image=return_m_img,
        borderwidth=0,
        height=45,
        width=size,
        command = lambda : (return_m.destroy(), main())

        )

        return_m.grid(row=0, column=4, sticky="nsew")
        dark_m = tk.Button(root,text="DARK", font=("Arial", 24),bg="black",fg="white",command= lambda : (set_dark()))
        dark_m.grid(row=1,column=1)
        white_m = tk.Button(root,text="BRIGHT", font=("Arial", 24),bg="white",fg="black",command= lambda : (set_white()))
        white_m.grid(row=1,column=2)
    def set_dark():
        global background_b,foreground_b
        background_b = "black"
        foreground_b = "white"
        root.config(bg="black")
        root.config(fg="white")

    def set_white():
        global background_b,foreground_b
        background_b = "white"
        foreground_b = "black"
        root.config(bg="white")
        root.config(fg="black")
    def typed_keys(key):
        global nus, result,key1,keys,possible_num
        possible_num = [str(i) for i in range(11)]
        print(possible_num)
        if key in possible_num:
            nus += str(key)
        elif str(key) == "+":
            plus_p()
        elif key == "-":
            minus_p()
        elif key == "*":
            times_p()
        elif key == "enter":
            return clicked()
        elif key == "." or key == ",":
            return make_comma()
        elif key == "backspace":
            remove()
        elif key == "esc":
            root.destroy()
            
        update_display(nus)
    def remove():
        global nus
        nus = nus[:-1]
        return nus
    def button_click(num):
        global result, key1, keys
        global nus
        nus += str(num)
        update_display(nus)

    def plus_p():
        global result, operation, nus
        if nus:
            result += float(nus)
            nus = ""
        operation = "+"
        update_display("+")
    def times_p():
        global result, operation, nus
        if nus:
            result = float(nus) if operation is None else result
            nus = ""
        operation = "*"
        update_display("*")

    def minus_p():
        global result, operation, nus
        if nus:
            result += float(nus)
            nus = ""
        operation = "-"
        update_display("-")
    def add_hover(btn):
        normal_bg = btn.cget("bg")
        btn.bind("<Enter>", lambda e: btn.config(bg="lightblue"))
        btn.bind("<Leave>", lambda e: btn.config(bg=normal_bg))
    def clicked():
        global result, nus, operation
        if not nus:
            return

        number = float(nus)
        print(f"number {number}")
        if operation == "+":
            result += number
        elif operation == "-":
            result -= number
        elif operation == "*":
            result *= number
        else:
            result = number

        result = round(result, 10)
        update_display(str(result))
        update_display1(str(result))
        nus = ""
        operation = None

    def make_comma():
        global nus
        if "." not in nus:
            nus += "."
            update_display(nus)

    def create_calc_num():
        num = 1
        for i in range(1, 4):
            for j in range(3):
                btn = tk.Button(
                    root,
                    text=str(num),
                    font=("Arial", 24),
                    command=lambda n=num: button_click(n), bg=background_b, fg=foreground_b
                )
                btn.grid(row=i, column=j, sticky="nsew")
                num += 1
                add_hover(btn)

        btn0 = tk.Button(root, text="0", font=("Arial", 24),
                command=lambda: button_click(0), bg=background_b, fg=foreground_b)
        btn0.grid(row=4, column=1, sticky="nsew")
        add_hover(btn0)
        btn_p = tk.Button(root, text=".", font=("Arial", 24),
                command=make_comma, bg=background_b, fg=foreground_b)
        btn_p.grid(row=4, column=0, sticky="nsew")
        add_hover(btn_p)

        btn_plus = tk.Button(root, text="+", font=("Arial", 24),
                command=plus_p, bg=background_b, fg=foreground_b)
        btn_plus.grid(row=1, column=3, sticky="nsew")
        add_hover(btn_plus)

        btn_minus = tk.Button(root, text="-", font=("Arial", 24),
                command=minus_p, bg=background_b, fg=foreground_b)
        btn_minus.grid(row=2, column=3, sticky="nsew")
        add_hover(btn_minus)

        btn_e = tk.Button(root, text="=", font=("Arial", 24),
                command=clicked, bg=background_b, fg=foreground_b)
        btn_e.grid(row=3, column=3, rowspan=2, sticky="nsew")
        add_hover(btn_e)
        btn_t = tk.Button(root, text="*", font=("Arial", 24),command=times_p, bg=background_b, fg=foreground_b)
        btn_t.grid(row=4, column=2, rowspan=1, sticky="nsew")
        add_hover(btn_t)
    
    create_calc_num()
    root.mainloop()
main()