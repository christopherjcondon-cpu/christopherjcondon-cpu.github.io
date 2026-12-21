import tkinter
from tkinter import messagebox, PhotoImage

import create_account, login_window, interface_window
#Creating the class DataGUI
class DataGUI:
    def __init__(self):
        #Creating Main Window Interface
        self.main_window = tkinter.Tk()
        self.main_window.title("Weather Analysis Program")
        self.main_window.minsize(width=700, height=600)
        self.main_window.resizable(False, False)

        #creating the frame container for the title of the window
        self.heading_frame = tkinter.Frame(self.main_window, width=700, height=100)
        self.heading_frame.grid(row=0, column=0, columnspan=7, padx=20)

        #creating the title of the window
        self.main_window.heading_label = tkinter.Label(
            self.main_window,
            text="Weather Data Collection and Analysis Program",
            font=("Helvetica", 20),
            fg="royalblue"
        )
        self.main_window.heading_label.grid(row=0, column=0, columnspan=7, padx=20)
        
        #Inserting an image
        try:
            photo = PhotoImage(file="Image/Weather_Image.gif")
            self.labelGIF = tkinter.Label(self.main_window, image=photo)
            self.labelGIF.image = photo
            self.labelGIF.grid(row=2, column=0, rowspan=5, columnspan=7, padx=10, pady=30)
        except tkinter.TclError:
            messagebox.showerror("Image Error", "Could not load Weather_Image.gif")
            photo = None

        #creating the login button to open the login window
        self.main_window.login_button = tkinter.Button(
            self.main_window,
            text = "User Login",
            width = 15,
            font = ("Helvetica", 11),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "green",
            activeforeground = "white",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.open_login_window
        )
        self.main_window.login_button.grid(row=7, column=1, sticky='w', padx=15, pady=(100, 10))

        #creating the create account button to open the create account window
        self.main_window.create_account_button = tkinter.Button(
            self.main_window,
            text="Create Account",
            width=22,
            font=("Helvetica", 11),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "gold",
            activeforeground = "black",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.open_create_account_window
        )
        self.main_window.create_account_button.grid(row=7, column=0, columnspan=7, padx=15, pady=(100, 10))

        #creating the cancel button to close the window
        self.main_window.quit_button = tkinter.Button(
            self.main_window,
            text="Cancel",
            width=15,
            font=("Helvetica", 11),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "red",
            activeforeground = "black",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.main_window.destroy
        )
        self.main_window.quit_button.grid(row=7, column=5, sticky='e', padx=15, pady=(100, 10))

    def open_create_account_window(self):
        ca_window = create_account.AccountGUI()
        self.main_window.create_account_button.config(state = 'disabled')
        self.main_window.login_button.config(state = 'normal')
        ca_window.account_window.protocol("WM_DELETE_WINDOW", lambda:(
            ca_window.account_window.destroy(),
            self.main_window.create_account_button.config(state='normal'),
            self.main_window.login_button.config(state='normal')
        ))
        ca_window.account_window.wait_window()
        self.main_window.create_account_button.config(state='normal')

    def open_login_window(self):
        login_win = login_window.LoginGUI(on_success=self.open_interface_window)
        self.main_window.login_button.config(state = 'disabled')
        self.main_window.create_account_button.config(state = 'normal')
        login_win.login_window.protocol("WM_DELETE_WINDOW", lambda:(
            login_win.login_window.destroy(),
            self.main_window.login_button.config(state='normal'),
            self.main_window.create_account_button.config(state='normal')
        ))
        login_win.login_window.wait_window()
        self.main_window.login_button.config(state = 'normal')

    def open_interface_window(self, username):
        interface_win = interface_window.InterfaceGUI()
        interface_win.interface_window.protocol("WM_DELETE_WINDOW", lambda:(
            interface_win.interface_window.destroy(),
            self.main_window.login_button.config(state='normal'),
            self.main_window.create_account_button.config(state='normal')
        ))

if __name__=="__main__":
    app = DataGUI()
    tkinter.mainloop()

#dataAnalysis = DataGUI()
