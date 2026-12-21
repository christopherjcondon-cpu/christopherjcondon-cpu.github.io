import tkinter
from tkinter import messagebox
#Creating the class AccountGUI
class AccountGUI:
    def __init__(self):
        #Creating Create Account Window Interface
        self.account_window = tkinter.Toplevel()
        self.account_window.title("Create New Account")
        self.account_window.minsize(width=500, height=300)
        self.account_window.resizable(False, False)

        #creating the frame container for the title of the window
        self.account_window.title_frame = tkinter.Frame(self.account_window)
        self.account_window.title_frame.grid(row=1, column=2, columnspan=6, pady=15)

        #creating the title of the window
        self.account_window.title_label = tkinter.Label(
            self.account_window.title_frame,
            text="Create Account",
            font=("Helvetica", 20),
            fg="Black"
        )
        self.account_window.title_label.grid(row=1, column=2, columnspan=6, pady=15)

        #creating the entry box for the username
        self.account_window.userName_entry = tkinter.Entry(
            self.account_window,
            width=15,
            justify='center',
            font=("Helvetica", 12))
        self.account_window.userName_entry.grid(row=2, column=3, sticky='W', pady=15)

        #creating frame to label the username entry box
        self.account_window.username_frame = tkinter.Frame(width=50, height=100)
        self.account_window.username_frame.grid(row=2, column=2, sticky='E', pady=15)

        #creating the label/title of the username entry box
        self.account_window.username_label = tkinter.Label(
            self.account_window,
            text="Username: ",
            font=("Helvetica", 12),
            fg="black"
        )
        self.account_window.username_label.grid(row=2, column=2, sticky='E', pady=15)

        #creating the entry box for the password
        self.account_window.password_entry = tkinter.Entry(
            self.account_window,
            width=15,
            justify='center',
            font=("Helvetica", 12))
        self.account_window.password_entry.grid(row=4, column=3, sticky='W', pady=15)

        #creating the frame to label the password entry box
        self.account_window.password_frame = tkinter.Frame(width=100, height=100)
        self.account_window.password_frame.grid(row=4, column=2, sticky='E', pady=15)

        #creating the label/title of the password entry box
        self.account_window.password_label = tkinter.Label(
            self.account_window,
            text="Password: ",
            font=("Helvetica", 12),
            fg="black"
        )
        self.account_window.password_label.grid(row=4, column=2, sticky='E', pady=15)

        #creating the create account button
        self.account_window.create_account_button = tkinter.Button(
            self.account_window,
            text = "Create Account",
            width = 13,
            font = ("Helvetica", 12),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "gold",
            activeforeground = "black",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.verify_new_user)
        self.account_window.create_account_button.grid(row=5, column=2, padx=50, pady=30)

        #creating the cancel button
        self.account_window.quit_button = tkinter.Button(
            self.account_window,
            text = "Cancel",
            width = 13,
            font = ("Helvetica", 11),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "red",
            activeforeground = "black",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.account_window.destroy)
        self.account_window.quit_button.grid(row=5, column=3, padx=50, pady=30)

        #creating the frame to label the password rules
        self.account_window.heading_frame = tkinter.Frame(width=100, height=100)
        self.account_window.heading_frame.grid(row=3, column=2, columnspan=2, pady=15)

        rules = (
            "Password must be at least 9 characters long,\n"
            "contain at least one number,\n"
            "contain at least one upper-case letter, \n"
            "and at least one lower-case letter."
        )

        #creating the label for the rules for creating a password
        self.account_window.heading_label = tkinter.Label(
            self.account_window,
            text=rules,
            font=("Helvetica", 12),
            fg="black"
        )
        self.account_window.heading_label.grid(row=3, column=2, columnspan=2, pady=15)

    #Verifying if username exists
    def verify_new_user(self):
        valid = True
        newUser = self.account_window.userName_entry.get().strip()
        print('newUser is: ' + newUser + '\n')
        try:
            with open('accounts.txt', 'r') as file:
                for line in file:
                    stored_user,_=line.strip().split(':', 1)
                    if newUser == stored_user:
                        valid = False
                        break
        except FileNotFoundError:
            print('accounts.txt not found - will be created.')

        if not valid:
            tkinter.messagebox.showerror(
                'Error', 'That user name already exists.'
            )
            self.account_window.userName_entry.delete(0, tkinter.END)
            self.account_window.userName_entry.focus_force()
        else:
            self.verify_new_password(newUser)

    #Verifying password meets parameters
    def check_password_strength(self, password):
        #Creating a rule that the password must be 9 characters long and error message
        if len(password) < 9:
            tkinter.messagebox.showerror(
                "Error",
                "Password must be at least 9 characters long."
            )
            return False

        #Creating a rule that the password must contain at least one upper-case letter
        if not any(c.isupper() for c in password):
            tkinter.messagebox.showerror(
                "Error",
                "Password must contain at least one upper-case letter."
            )
            return False

        #Creating a rule that the password must contain at least one lower-case letter
        if not any(c.islower() for c in password):
            tkinter.messagebox.showerror(
                "Error",
                "Password must contain at least one upper-case letter."
            )
            return False

        #Creating a rule that the password must contain at least one number
        if not any (c.isdigit() for c in password):
            tkinter.messagebox.showerror(
                "Error",
                "Password must contain at least one number."
            )
            return False

        return True
    
    #Once password has met the parameters, the account is created.
    def verify_new_password(self, user):
        txt = self.account_window.password_entry.get().strip()
        print('Getting Password: ' + txt)

        if self.check_password_strength(txt):
            with open('accounts.txt', 'a') as file:
                file.write(f"{user}:{txt}\n")
            tkinter.messagebox.showinfo('Account Creation', 'Account Successfully Created.')
            self.account_window.destroy()
        else:
            self.account_window.password_entry.delete(0, tkinter.END)
            self.account_window.password_entry.focus_force()

if __name__=="__main__":
    app = AccountGUI()
    tkinter.mainloop()


#dataAnalysis = AccountGUI()
