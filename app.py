from tkinter import *
from tkinter import filedialog,messagebox,font


root=Tk()
root.geometry("600x600")
root.title("Notepad")
root.config(bg='lightblue')
root.resizable(False,False)

def save_file():
    open_file=filedialog.asksaveasfile(mode='w',defaultextension='.txt')
    if open_file is None:
        return
    text=str(entry.get(1.0,END))
    open_file.write(text)
    open_file.close()
    messagebox.showinfo("Saved", "File saved successfully!")

def open_file():
    file=filedialog.askopenfile(mode='r',filetypes=[('text file','*.txt')])
    if file is not None:
        content=file.read()
        entry.delete(1.0,END)
        entry.insert(INSERT,content)
        messagebox.showinfo("Opened", "File loaded successfully!")

def clear_text():
    entry.delete(1.0,END)

def toggle_theme():
    global dark_mode
    dark_mode = not dark_mode
    if dark_mode:
        root.config(bg='#1e1e1e')
        entry.config(bg='#2d2d2d', fg='white', insertbackground='white')
        theme_btn.config(text="Light Mode")
        status_label.config(bg='#1e1e1e', fg='white')
    else:
        root.config(bg='lightblue')
        entry.config(bg='white', fg='black', insertbackground='black')
        theme_btn.config(text="Dark Mode")
        status_label.config(bg='lightblue', fg='black')

def high_light():
    try:
        entry.selection_get()
        start=entry.index(SEL_FIRST)
        end=entry.index(SEL_LAST)
        
    except TclError:
        messagebox.showwarning("No Selection", "Please select some text to highlight.")
        return
    entry.tag_add("highlight", start, end)
    entry.tag_config("highlight", background="yellow", foreground="black")
def increase_font():
    current_size=text_font['size']
    text_font.config(size=current_size + 2)
def decrease_font():
    current_size=text_font['size']
    if current_size>12:
        text_font.config(size=current_size -2)

def update_word_count(event=None):
    text=entry.get(1.0,END)
    words=len(text.split())
    char=len(text)-1
    status_label.config(text=f"Words:{words} | characters:{char}")

def autosave_reminder():
    messagebox.showinfo('Reminder',"Don’t forget to save your work!")
    root.after(300000,autosave_reminder)


text_font=font.Font(family="arial",size=15)


Button(root,width='12',height='2',bg='#fff',text='save file',command=save_file).place(x=20,y=10)
Button(root,width='12',height='2',bg='#fff',text='open file',command=open_file).place(x=120,y=10)
Button(root, width='12', height=2, bg='#fff', text='Clear', command=clear_text).place(x=220, y=10)
Button(root, width='12', height=2, bg='#fff', text='High Light', command=high_light).place(x=420, y=10)

#  theme
theme_btn = Button(root, width='12', height=2, bg='#fff', text='Dark Mode', command=toggle_theme)
theme_btn.place(x=320, y=10)

#  font size
Button(root, text="A+", width=4, height=1, bg='#fff', command=increase_font).place(x=540, y=6)
Button(root, text="A-", width=4, height=1, bg='#fff', command=decrease_font).place(x=540, y=32)


entry=Text(root,height='33',width='72',wrap=WORD,font=text_font)
entry.place(x=10,y=60)
entry.bind("<KeyRelease>", update_word_count)

#  status
status_label = Label(root, text="Words: 0 | Characters: 0", bg='lightblue', fg='black', font=("Arial", 10))
status_label.pack(side=BOTTOM, fill=X)

# Start me light mode
dark_mode = False

root.after(300000, autosave_reminder)
root.mainloop()