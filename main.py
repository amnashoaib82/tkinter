from tkinter import *
window = Tk()
window.title("My First GUI Program")
window.geometry("300x300")
greeting = Label(text="Hello, Tkinter!", fg="blue", bg="yellow")
button = Button(text="Click Me", fg="red", bg="black")
entry = Entry(fg='blue', bg='yellow', width=50)
greeting.pack()
button.pack()
entry.pack()
frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()
label = Label(master=frame, text="This is inside the frame")
label.pack()
textbox = Text(fg='green', bg='yellow')
textbox.pack()
window.mainloop()


