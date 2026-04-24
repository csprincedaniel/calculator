from tkinter import *
import ast

root = Tk()

def get_number(num):
    
    display.insert(END, num)

def get_operation(operator):
    display.insert(END, operator)

def clear_all():
    display.delete(0,END)


def calculate():
    formula = display.get()
    try:
        node = ast.parse(formula, mode="eval")
        result = eval(compile(node, '<string>', 'eval'))
        clear_all()
        display.insert(0, result)
    except Exception:
        clear_all()
        display.insert(0, "Error")

def delete():
    curr = display.get()
    length = len(curr)
    if length:
        newstring = curr[:-1]
        clear_all() #aka, display.delete(0, END)
        display.insert(0, newstring)
    else:
        print("didn't run")
        clear_all()
        display.insert(0, "")

root.geometry("400x400")
root.config(bg="grey")

display = Entry(root)
display.grid(row=1, columnspan=6)

count = 1
for x in range(3):
    for y in range(3):
        button = Button(root, text = count, width=2, height=2, command = lambda c=count: get_number(c))                       
        count +=1

        button.grid(row=2+x, column=y)

button = Button(root, text="0",width=2, height=2, command = lambda : get_number(0))
button.grid(row=5, column=1)

operations = ["+", "-", "*", "/", "*3.14", "%", "(", ")", "**", "**2"]


for x in range(len(operations)):
    button = Button(root, text = operations[x], width=2, height=2, command = lambda txt=operations[x]: get_operation(txt))

    cols = 3
    row = x // cols
    col = x % cols

    button.grid(row = row+2, column = col+3)

AC = Button(root, text="AC", width=2, height=2, command=clear_all)
AC.grid(row=5, column=0)

eql = Button(root, text="=", width=2, height=2, command = calculate)
eql.grid(row=5, column=2)

dele = Button(root, text="del", width=2, height=2, command = delete)
dele.grid(row=5, column=4)

root.mainloop()