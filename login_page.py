import tkinter as tk #Import Tkinter as tk (shortened)

root = tk.Tk() #Creates the window

Titel = root.title("Login") #Title of the window

Fenstergröße =root.geometry("400x600")

root.configure(bg="#1e1e2e") #Background color, configure
#changes the properties of an element, bg stands for background
#and 1e1e2e is a hex color code, but you can also simply
#enter a color name, for example "black" or "white"

Fenstergrößesperren = root.resizable(False,False)
#Prevents the window from being resized
#(width, height)

title = tk.Label(root, text="Welcome Back",font=("Arial", 24, "bold"),bg="#1e1e2e",fg="white")
#Creates a text label with a color and font
#bg stands for background and fg stands for foreground

title.pack(pady=40) #pack automatically positions an element
#inside its parent window or frame.
#pady means that vertical padding is added.
#For example, pady=20 adds 20 pixels of vertical space.

username_entry = tk.Entry(root,font=("Arial",14),width=25)
#Entry creates a field where the user can enter text.
#width determines the width of the input field in characters.

username_label = tk.Label(root,text="Username",font=("Arial",14),bg="#1e1e2e",fg="white")
username_label.pack(padx=30)

username_entry.pack(pady=10)
#Positions the input field inside the window.

password_entry = tk.Entry(root,font=("Arial",14),width=25,show="*")
#Works the same way as the username field.
#show replaces the entered characters with asterisks.

password_label = tk.Label(root,text="Password",font=("Arial",14),bg="#1e1e2e",fg="white")
password_label.pack(padx=(30))

password_entry.pack(pady=10)

login_button = tk.Button(root,text="LOGIN",font=("Arial",14,"bold"),bg="#5865F2",fg="white",width=20,relief="flat")
#Button creates a clickable button.
#relief determines the appearance of the button.
#Other options include groove, raised, sunken, ridge, and solid.

login_button.pack(pady=30)

root.mainloop()
#Starts Tkinter's main event loop.

#Additional notes:
#padx = horizontal padding
#pady = vertical padding
