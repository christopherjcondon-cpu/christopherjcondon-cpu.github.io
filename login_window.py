import tkinter
from tkinter import messagebox, PhotoImage
#Creating the class LoginGUI
class LoginGUI:
    def __init__(self, on_success=None):
        #Once login is successful, it calls back to the main_window and initiates the interface_window
        self.on_success = on_success
        #Creating the Login Window Interface
        self.login_window = tkinter.Toplevel()
        self.login_window.title("Login")
        self.login_window.minsize(width=400, height=300)
        self.login_window.resizable(False, False)

        #creating the frame container for the title of the program
        self.login_window.title_frame = tkinter.Frame(self.login_window)
        self.login_window.title_frame.grid(row=1, column=1, columnspan=2, padx=5, pady=30)

        #creating the title of the window
        self.login_window.title_label = tkinter.Label(
            self.login_window.title_frame,
            text="Account Login",
            font=("Helvetica", 20),
            fg="Black"
        )
        self.login_window.title_label.grid(row=1, column=1, columnspan=2, padx=5, pady=30)

        #Inserting image into the login window
        photo = PhotoImage(file="Image/login_image.gif")
        self.labelGIF = tkinter.Label(self.login_window, image=photo)
        self.labelGIF.image = photo
        self.labelGIF.grid(row=1, column=2, columnspan=2, padx=5, pady=30)
            
        #creating the entry box for the username
        self.login_window.username_entry = tkinter.Entry(
            self.login_window,
            width=20,
            justify='center',
            font=("Helvetica", 12))
        self.login_window.username_entry.grid(row=3, column=2, pady=15)

        #creating the frame to label/title the username entry box
        self.login_window.username_frame = tkinter.Frame(width=100, height=100)
        self.login_window.username_frame.grid(row=3, column=1, pady=15)

        #creating the label/title to the username entry box
        self.login_window.username_label = tkinter.Label(
            self.login_window,
            text="Username: ",
            font=("Helvetica", 12),
            fg="black")
        self.login_window.username_label.grid(row=3, column=1, pady=15)

        #creating the entry box for the password
        self.login_window.password_entry = tkinter.Entry(
            self.login_window,
            width=20,
            justify='center',
            font=("Helvetica", 12),
            show='*')
        self.login_window.password_entry.grid(row=4, column=2, pady=15)

        #creating the frame to label/title the password entry box
        self.login_window.password_frame = tkinter.Frame(width=100, height=100)
        self.login_window.password_frame.grid(row=4, column=1, pady=15)

        #creating the label/title for the password entry box
        self.login_window.password_label = tkinter.Label(
            self.login_window,
            text="Password",
            font=("Helvetica", 12),
            fg = "black")
        self.login_window.password_label.grid(row=4, column=1, pady=15)

        #creating the "Sign In" button
        self.login_window.login_button = tkinter.Button(
            self.login_window,
            text = "Sign In",
            width = 15,
            font = ("Helvetica", 12),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "green",
            activeforeground = "white",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.verify_user)
        self.login_window.login_button.grid(row=6, column=1, padx=25, pady=15)
        self.login_window.password_entry.bind('<Return>', lambda event: self.verify_user())

        #creating the cancel button
        self.login_window.quit_button = tkinter.Button(
            self.login_window,
            text = "Cancel",
            width = 15,
            font=("Helvetica", 12),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "red",
            activeforeground = "black",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.login_window.destroy)
        self.login_window.quit_button.grid(row=6, column=3, padx=25, pady=15)
    #Verifying if the username and password exist in the accounts.txt file and are correct
    def verify_user(self):
        username = self.login_window.username_entry.get().strip()
        password = self.login_window.password_entry.get().strip()
        
        if not username or not password:
            tkinter.messagebox.showwarning("Error", "Please enter a valid username and password.")
            return
            
        #Accessing the accounts.txt file where the username and password are kept.
        try:
            with open('accounts.txt', 'r') as file:
                for line in file:
                    stored_user, stored_pass = line.strip().split(':', 1)
                    if username == stored_user:
                        if password == stored_pass:
                           tkinter.messagebox.showinfo("Success", f"Welcome, {username}!")
                           self.login_window.destroy()
                           if self.on_success: #Once a username and password are accepted, it calls back to the main to open the interface_window
                               self.on_success(username)
                           return
                        else:
                            tkinter.messagebox.showerror("Invalid Password", "Invalid Password. Try again.")
                            self.login_window.password_entry.delete(0, tkinter.END)
                            return
            
            messagebox.showerror("Invalid Username", "That username does not exist.")
            self.login_window.username_entry.delete(0, tkinter.END)
            self.login_window.password_entry.delete(0, tkinter.END)

        except FileNotFoundError:
            messagebox.showerror("Error", "accounts.txt not found.Please create an account first.")

    #Function that keeps login window open when a password or username is incorrectly entered.
    def keep_login_window_open():
        root = tkinter.Tk()
        root.withdraw()
        app = LoginGUI()
        root.mainloop()

if __name__=="__main__":
    keep_login_window_open()

#dataAnalysis = LoginGUI()      
            
