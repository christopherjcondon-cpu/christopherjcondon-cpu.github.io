import tkinter
import tkinter.ttk as ttk
from tkinter import messagebox, PhotoImage, filedialog
import traceback

data_storage = []

#Creating the class Calculate
class Calculate:
    #Creating the object that will hold the output generated from the user input.
    def __init__(self, temp, wind_speed, dew_point):
        self.temp = temp
        self.wind_speed = wind_speed
        self.dew_point = dew_point

    #Creating the function that will calculate wind chill
    def wind_chill(self):
        if self.temp <=50.0 and self.wind_speed >= 3.0:
            wc = 35.74 + (0.6215 * self.temp) - (35.75 * (self.wind_speed ** 0.16)) + (0.4275 * self.temp * (self.wind_speed ** 0.16))
            return round(wc, 2)
        else:
            return None

    #Creating the function that will calculate cloud base
    def cloud_base(self):
        temp_spread = self.temp - self.dew_point
        cloud_base = (temp_spread / 4.4) * 1000
        return round(cloud_base, 2)

#Creating the class DisplayData
class DisplayData:
    open_window = None

    def __init__(self, display_button):
        #Disabling the Show Data File button when Data File window is open
        if DisplayData.open_window:
            DisplayData.open_window.refresh_data()
            return

        #Disabling the show data button when the window is open
        self.display_button = display_button
        self.display_button.config(state="disabled")

        #Creating the DisplayData window
        self.data_window = tkinter.Toplevel()
        DisplayData.open_window = self
        self.data_window.title("Weather Output Data")
        self.data_window.minsize(width=650, height=300)
        self.data_window.resizable(False, False)
        self.data_window.protocol("WM_DELETE_WINDOW", self.on_close)

        #Creating the drop down menu for the DisplayData window
        menubar = tkinter.Menu(self.data_window)
        file_menu = tkinter.Menu(menubar, tearoff=0)
        file_menu.add_command(label = "Save As...", command=self.save_file)
        file_menu.add_command(label = "Open...", command=self.open_file)
        file_menu.add_separator()
        file_menu.add_command(label = "Exit", command=self.on_close)
        menubar.add_cascade(label = "File", menu=file_menu)
        self.data_window.config(menu=menubar)

        #Setting the font for the headers and data entries
        self.header_font=("Helvetica", 12, "bold")
        self.data_font=("Helvetica", 12)

        #Creating a scrollable frame
        self.container = tkinter.Frame(self.data_window)
        self.container.pack(fill="both", expand=True)

        self.canvas = tkinter.Canvas(self.container)
        self.scrollbar = tkinter.Scrollbar(self.container, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.data_frame = tkinter.Frame(self.canvas)
        self.canvas.create_window((0,0), window=self.data_frame, anchor="nw")

        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(-1*int(e.delta/120), "units"))

        #Creating the headers for each column of data
        self.headers = ["Temperature (°F)", "Wind (mph)", "Dew (°F)", "Wind Chill (°F)", "Cloud Base (ft)"]
        for col, text in enumerate(self.headers):
            tkinter.Label(self.data_frame, text=text, font=self.header_font).grid(row=0, column=col, padx=10, pady=5)
        
        #Creating a separator line to go under the header
        separator = ttk.Separator(self.data_frame, orient="horizontal")
        separator.grid(row=1, column=0, columnspan=5, sticky="ew", pady=(0,5))

        self.data_frame_start_row = 2
        self.data_labels = []
        self.refresh_data()

    def save_file(self):
        if not data_storage:
            messagebox.showrunning("Warning", "No data available to save!")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension = ".txt",
            filetypes = [("Text Files", "*.txt")],
            title = "Save Analysis Data"
        )

        if file_path:
            try:
                with open(file_path, "w") as file:
                    file.write("\t".join(self.headers) + "\n")
                    for entry in data_storage:
                        file.write("\t".join(str(item) for item in entry) + "\n")
                messagebox.showinfo("Success", "File saved successfully!")
            except Exception:
                messagebox.showerror("Error", f"Could not save file:\n{traceback.format_exc()}")

    def open_file(self):
        file_path = filedialog.askopenfilename(
            defaultextension = ".txt",
            filetypes = [("Text Files", "*.txt")],
            title = "Open Saved Analysis"
        )

        if file_path:
            try:
                with open(file_path, "r") as  file:
                    lines = file.readlines()[1:]
                    data_storage.clear()

                    for line in lines:
                        values = line.strip().split("\t")
                        try:
                            parsed = [
                                float(values[0]),
                                float(values[1]),
                                float(values[2]),
                                float(values[3]) if values[3] not in ("N/A", "") else "N/A",
                                float(values[4])
                            ]
                            data_storage.append(parsed)
                        except:
                            pass

                self.refresh_data()
                messagebox.showinfo("Success", "File loaded successfully!")
            except Exception:
                messagebox.showerror("Error", f"Could not open file:\n{traceback.format_exc()}")

    #Creating the method for when the data display window is open, it will automatically refresh and display new data when it is entered
    def refresh_data(self):
        #Removing old labels
        for row in self.data_labels:
            for lbl in row:
                lbl.destroy()
        self.data_labels =[]

        #Adds a new entry line for every new data entry
        for i, entry in enumerate(data_storage, start=self.data_frame_start_row):
            row_labels = [
                tkinter.Label(self.data_frame, text=f"{entry[0]}°F", font = self.data_font),
                tkinter.Label(self.data_frame, text=f"{entry[1]} mph", font = self.data_font),
                tkinter.Label(self.data_frame, text=f"{entry[2]}°F", font = self.data_font),
                tkinter.Label(self.data_frame, text=f"{entry[3]}°F", font = self.data_font),
                tkinter.Label(self.data_frame, text=f"{entry[4]} ft", font = self.data_font),
            ]
            for col, lbl in enumerate(row_labels):
                lbl.grid(row=i, column=col, padx=10)
            self.data_labels.append(row_labels)

        self.data_frame.update_idletasks()
        self.canvas.config(scrollregion=self.canvas.bbox("all"))

    #Re-enables the Show Data Button
    def on_close(self):
        self.display_button.config(state="normal")
        DisplayData.open_window = None
        self.data_window.destroy()

#Creating the class InterfaceGUI
class InterfaceGUI:
    def __init__(self):
        #Creating the Account Interface Window
        self.interface_window = tkinter.Toplevel()
        self.interface_window.title("Weather Analysis Program")
        self.interface_window.minsize(width=575, height=850)
        self.interface_window.resizable(False, False)

        #Creating the frame container for the title of the window
        self.interface_window.title_frame = tkinter.Frame(self.interface_window)
        self.interface_window.title_frame.grid(row=1, column=1, columnspan=3, pady=10)

        #Creating the title of the window
        self.interface_window.title_label = tkinter.Label(
            self.interface_window.title_frame,
            text="Weather Data Analysis",
            font=("Helvetica", 20),
            fg="Black"
        )
        self.interface_window.title_label.grid(row=1, column=1, columnspan=2, pady=10)

        #Inserting image into the interface window
        photo = PhotoImage(file="Image/Account_Image.gif")
        self.labelGIF = tkinter.Label(self.interface_window, image=photo)
        self.labelGIF.image = photo
        self.labelGIF.grid(row=2, column=1, columnspan=3, padx=20, pady=10)

        #Creating the frame for the instructions to enter the temperature       
        self.interface_window.degfah_frame = tkinter.Frame(width=100, height=12)
        self.interface_window.degfah_frame.grid(row=5, column=1)

        #The instructions to enter the temperature
        self.interface_window.degfah_label=tkinter.Label(
            self.interface_window,
            text="Enter the temperature in degrees fahrenheit(°F): ",
            font=("Helvetica", 12),
            fg="black")
        self.interface_window.degfah_label.grid(row=5, column=1, sticky='w', padx=20, pady=30)

        #Creating the user entry box where the temperature will be entered
        self.interface_window.degfah_entry = tkinter.Entry(
            self.interface_window,
            width=20,
            justify='center',
            font=("Helvetica", 12))
        self.interface_window.degfah_entry.grid(row=5, column=3, pady=30)

        #Creating the frame for the instructions to enter the wind speed
        self.interface_window.wind_frame = tkinter.Frame(width=100, height=12)
        self.interface_window.wind_frame.grid(row=7, column=1, columnspan=3)

        #The instructions to enter the wind speed
        self.interface_window.wind_label = tkinter.Label(
            self.interface_window,
            text="Enter the wind speed in mph: ",
            font=("Helvetica", 12),
            fg="black")
        self.interface_window.wind_label.grid(row=7, column=1, sticky='w', padx=20, pady=30)

        #Creating the user entry box where the wind speed will be entered
        self.interface_window.wind_entry = tkinter.Entry(
            self.interface_window,
            width=20,
            justify='center',
            font=("Helvetica", 12))
        self.interface_window.wind_entry.grid(row=7, column=3, pady=30)

        #Creating the frame for the instructions to enter the dew temperature
        self.interface_window.dew_frame = tkinter.Frame(width=100, height=12)
        self.interface_window.dew_frame.grid(row=9, column=1)

        #The instructions to enter the dew temperature
        self.interface_window.dew_label = tkinter.Label(
            self.interface_window,
            text="Enter the dew point in degrees fahrenheit(°F): ",
            font=("Helvetica", 12),
            fg="black")
        self.interface_window.dew_label.grid(row=9, column=1, sticky='w', padx=20, pady=30)

        #Creating the entry box where the dew temperature will be entered
        self.interface_window.dew_entry = tkinter.Entry(
            self.interface_window,
            width=20,
            justify='center',
            font=("Helvetica", 12))
        self.interface_window.dew_entry.grid(row=9, column=3, pady=30)

        #Creating the frame for the label of the wind chill factor temperature
        self.interface_window.chill_frame = tkinter.Frame(width=100, height=12)
        self.interface_window.chill_frame.grid(row=11, column=1)

        #Creating the label of the wind chill factor temperature and the output display for windchill.
        self.interface_window.chill_label = tkinter.Label(
            self.interface_window,
            text = "The wind chill factor in degrees fahrenheit(°F):",
            font=("Helvetica", 12),
            fg="black",
            justify = tkinter.LEFT)
        self.interface_window.chill_label.grid(row=11, column=1, sticky='w', padx=20, pady=30)
        self.interface_window.chill_value = tkinter.Label(
            self.interface_window,
            text="-",
            font=("Helvetica", 12),
            fg="black")
        self.interface_window.chill_value.grid(row=11, column=3, pady=30)

        #Creating the frame for the label of the cloud base altitude
        self.interface_window.cloud_frame = tkinter.Frame(width=100, height=12)
        self.interface_window.cloud_frame.grid(row=13, column=1)

        #Creating the label of the cloud base altitude and the output display for cloud base
        self.interface_window.cloud_label = tkinter.Label(
            self.interface_window,
            text="The cloud base altitude in feet is: ",
            font=("Helvetica", 12),
            fg="black")
        self.interface_window.cloud_label.grid(row=13, column=1, sticky='w', padx=20, pady=30)
        self.interface_window.cloud_value = tkinter.Label(
            self.interface_window,
            text="-",
            font=("Helvetica", 12),
            fg="black")
        self.interface_window.cloud_value.grid(row=13, column=3, pady=30)

        #Creating the 'Show Data File' button
        self.interface_window.file_button = tkinter.Button(
            self.interface_window,
            text = "Show File Data",
            width = 15,
            font = ("Helvetica", 12),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "green",
            activeforeground = "white",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=lambda: DisplayData(self.interface_window.file_button)
        )
        self.interface_window.file_button.grid(row=15, column=1, sticky='w', padx=25, pady=15)

        #Creating the 'Compute' button
        self.interface_window.calc_button = tkinter.Button(
            self.interface_window,
            text = "Compute",
            width = 17,
            font = ("Helvetica", 12),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "gold",
            activeforeground = "black",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.valid_and_calc
        )
        self.interface_window.calc_button.grid(row=15, column=1, columnspan=3, padx=25, pady=15)

        #Creating the 'Cancel' button
        self.interface_window.quit_button = tkinter.Button(
            self.interface_window,
            text = "Cancel",
            width = 15,
            font = ("Helvetica", 12),
            bg = "whitesmoke",
            fg = "black",
            activebackground = "red",
            activeforeground = "black",
            relief=tkinter.GROOVE,
            bd = 6,
            cursor = "arrow",
            command=self.interface_window.destroy
        )
        self.interface_window.quit_button.grid(row=15, column=3, sticky='e', padx=25, pady=15)

    #Creating a entry new entry row for weather data output
    def create_entry_row(self, text, row, attr_name):
        tkinter.Label(
            self.interface_window,
            text=text,
            font=("Helvetica", 12),
            fg="black"
        ).grid(row=row, column=1, sticky='w', padx=20, pady=30)

        entry = tkinter.Entry(
            self.interface_window,
            width=20,
            justify='center',
            font=("Helvetica", 12)
        )
        entry.grid(row=row, column=3, pady=30)
        setattr(self.interface_window, attr_name, entry)

    #Creating a weather data output row
    def create_output_row(self, text, row, value_attr):
        tkinter.Label(
            self.interface_window,
            text=text,
            font=("Helvetica", 12),
            fg="black",
            justify=tkinter.LEFT
        ).grid(row=row, column=1, sticky='w', padx=20, pady=30)

        value_label = tkinter.Label(
            self.interface_window,
            text="-",
            font=("Helvetica", 12),
            fg="black"
        )
        value_label.grid(row=row, column=3, pady=30)
        setattr(self.interface_window, value_attr, value_label)

    #Validating wind speed data that was entered
    def validate_wind(self, value):
        try:
            v = float(value)
            if v < 0: return "Wind speed cannot be negative."
            if v > 250: return "Wind speed cannot exceed 250 mph."
        except ValueError:
            return "Please enter a numeric value for wind."
        return None

    def validate_temperature(self, value):
        try:
            t = float(value)
            if t < -128.6: return "Temperature cannot go below -128.6°F."
            if t > 134.0: return "Temperature cannot exceed 134.0°F."
        except ValueError:
            return "Please enter a numeric value for temperature."
        return None

    #Validating dew point data that was entered
    def validate_dew_point(self, temp, dew):
        try:
            t = float(temp)
            d = float(dew)
            if d > t: return "Dew point cannot be greater than temperature."
            if d < -148: return "The dew point cannot be lower than -148°F."
            if d > 95: return "The dew point cannot be higher than 95°F."
        except ValueError:
            return "Please enter a numeric value for dew point."
        return None

    #Warning labeled cleared when correct data is entered
    def clear_warning_if_exists(self):
        if hasattr(self.interface_window, "warning_label"):
            self.interface_window.warning_label.destroy()
            del self.interface_window.warning_label

    #Warning label if wind chill cannot be calculated
    def update_warning_label(self, wc):
        if wc is None:
            self.interface_window.chill_value.config(text="N/A")
            self.interface_window.warning_label = tkinter.Label(
                self.interface_window,
                text="*The temperature must be 50.0°F or lower, and have a \n"
                     "wind speed of 3.0 mph or higher to calculate wind chill*\n",
                font=("Helvetica", 12, "bold"),
                fg="red",
                wraplength=500,
                justify="center"
            )
            self.interface_window.warning_label.grid(row=12, column=1, columnspan=3)
        else:
            self.interface_window.chill_value.config(text=f"{wc}°F")

    #Creating a function that validates the user entry information and displays the output
    def valid_and_calc(self):
        temp_value = self.interface_window.degfah_entry.get()
        wind_value = self.interface_window.wind_entry.get()
        dew_value = self.interface_window.dew_entry.get()

        for validator, args in [
            (self.validate_wind, (wind_value,)),
            (self.validate_temperature, (temp_value,)),
            (self.validate_dew_point, (temp_value, dew_value))
        ]:
            error = validator(*args)
            if error:
                messagebox.showerror("Error", error)
                return

        try:
            temp, wind, dew = float(temp_value), float(wind_value), float(dew_value)
            calc = Calculate(temp, wind, dew)
            wc = calc.wind_chill()
            cb = calc.cloud_base()

            self.clear_warning_if_exists()
            self.interface_window.cloud_value.config(text = f"{cb} feet")
            self.update_warning_label(wc)

            data_storage.append([temp, wind, dew, wc if wc is not None else "N/A", cb])
            if DisplayData.open_window:
                DisplayData.open_window.refresh_data()
        except ValueError:
            messagebox.showerror("Error", "Please enter numeric values for all fields.")
        

if __name__=="__main__":
    app = InterfaceGUI()
    tkinter.mainloop()

        
#dataAnalysis = InterfaceGUI()
