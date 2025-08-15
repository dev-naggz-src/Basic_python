import tkinter as tk


# Function to update the expression in the entry box
def press(num):
    # point out the global expression variable
    global expression

    # concatenation of string
    expression = expression + str(num)

    # update the expression by using set method
    equation.set(expression)


# Function to evaluate the final expression
def equalpress():
    # Try and except statement is used for handling the errors like zero division error etc.
    try:
        global expression

        # eval function evaluate the expression
        # and str function convert the result into string
        total = str(eval(expression))

        equation.set(total)

        # initialize the expression variable by empty string
        expression = ""

    except:
        equation.set(" error ")
        expression = ""


# Function to clear the contents of text entry box
def clear():
    global expression
    expression = ""
    equation.set("")


# Driver code
if __name__ == "__main__":
    # create a GUI window
    root = tk.Tk()

    # set the title of GUI window
    root.title("Simple Calculator")

    # set the configuration of GUI window
    root.geometry("270x150")

    # StringVar() is the variable class
    # we create an instance of this class
    equation = tk.StringVar()

    # create the text entry box for showing the expression.
    expression_field = tk.Entry(root, textvariable=equation)

    # grid method is used for placing the widgets at respective positions in table like structure.
    expression_field.grid(columnspan=4, ipadx=70)

    # create a Buttons and place at a particular location inside the root window .
    # when user press the button, the command or function affiliated to that button is executed .
    button1 = tk.Button(root, text=' 1 ', command=lambda: press(1), height=1, width=7)
    button1.grid(row=2, column=0)

    button2 = tk.Button(root, text=' 2 ', command=lambda: press(2), height=1, width=7)
    button2.grid(row=2, column=1)

    button3 = tk.Button(root, text=' 3 ', command=lambda: press(3), height=1, width=7)
    button3.grid(row=2, column=2)

    button4 = tk.Button(root, text=' 4 ', command=lambda: press(4), height=1, width=7)
    button4.grid(row=3, column=0)

    button5 = tk.Button(root, text=' 5 ', command=lambda: press(5), height=1, width=7)
    button5.grid(row=3, column=1)

    button6 = tk.Button(root, text=' 6 ', command=lambda: press(6), height=1, width=7)
    button6.grid(row=3, column=2)

    button7 = tk.Button(root, text=' 7 ', command=lambda: press(7), height=1, width=7)
    button7.grid(row=4, column=0)

    button8 = tk.Button(root, text=' 8 ', command=lambda: press(8), height=1, width=7)
    button8.grid(row=4, column=1)

    button9 = tk.Button(root, text=' 9 ', command=lambda: press(9), height=1, width=7)
    button9.grid(row=4, column=2)

    button0 = tk.Button(root, text=' 0 ', command=lambda: press(0), height=1, width=7)
    button0.grid(row=5, column=0)

    plus = tk.Button(root, text=' + ', command=lambda: press("+"), height=1, width=7)
    plus.grid(row=2, column=3)

    minus = tk.Button(root, text=' - ', command=lambda: press("-"), height=1, width=7)
    minus.grid(row=3, column=3)

    multiply = tk.Button(root, text=' * ', command=lambda: press("*"), height=1, width=7)
    multiply.grid(row=4, column=3)

    divide = tk.Button(root, text=' / ', command=lambda: press("/"), height=1, width=7)
    divide.grid(row=5, column=3)

    equal = tk.Button(root, text=' = ', command=equalpress, height=1, width=7)
    equal.grid(row=5, column=2)

    clear = tk.Button(root, text='Clear', command=clear, height=1, width=7)
    clear.grid(row=5, column='1')

    # start the GUI
    root.mainloop()
