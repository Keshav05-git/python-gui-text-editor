#Text Editor App-

import tkinter as tk
from tkinter import filedialog, messagebox #Submodules

#File Dialogue- for opening, saving(save as) any file
#Message Box- pop up messages
#To make GUI structure
root = tk.Tk() 
root.title("My 1st GUI Text Editor") #Showed on top of window
root.geometry("600x400")             #Gives size of main window(use alphabet x)

#Create text area-
text = tk.Text(
    root,                   #Means text will be inside our editor
    wrap =tk.WORD,          #Each word is printed together 
    font=("Helvetica", 12)  #Giving font style and size 
     
)
#Text should cover whole area of Text editor
text.pack(expand=True, fill=tk.BOTH)


#Main Logic starts now-

#function-1 to create new file
def new_file():
    text.delete(1.0 , tk.END)  #1st clear whole existing things written from index 1 to end

#function-2 to open a new file
def open_file():
    #open file dialogue-
    file_path= filedialog.askopenfilename(
        defaultextension=".txt", #means text will be opened by default
        filetypes= [("Text Files", "*.txt")]
    )

    if file_path:
        #open selected file (File Handling)
        with open(file_path, "r") as file:
            #Clear old text-
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read) #inserting content of file

#Function 3 - Save the file
def save_file():
    #Open save file dialog
    file_path= filedialog.asksaveasfilename(
        defaultextension=".txt", #means text will be opened by default
        filetypes= [("Text Files", "*.txt")]
    )

    if file_path:   #If file path recived
        #Open file in write mode-
        with open(file_path, "w") as file: 
            file.write(text.get(1.0, tk.END)) #To save/store all content of text file form start to end

    messagebox.showinfo("Info", "File saved successfully")

#To make main menu juda ho root se-
#Create Menu Bar

menu= tk.Menu(root)
root.config(menu=menu)
file_menu= tk.Menu(menu)

#Options to show- new open save exit

#Add file menu to menu bar-
menu.add_cascade(label="File", menu=file_menu)  #adding file to menu bar

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

#Starts and keeps the window open (Likhna he likhna hai)
root.mainloop()




