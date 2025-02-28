from tkinter import *

# Function to convert miles to kilometers
def miles_to_km():
    miles = entry.get()
    if miles.isnumeric():  # Ensure input is a number
        km = float(miles) * 1.60934
        result_label.config(text=f"{km:.2f} km")  # Display result with 2 decimal places
    else:
        result_label.config(text="Invalid Input")

# Create main window
window = Tk()
window.title("Miles to Kilometers Converter")
window.minsize(width=300, height=150)
window.config(padx=20, pady=20)

# Entry for miles input
entry = Entry(width=10)
entry.grid(row=0, column=1)
entry.insert(END, "0")

# Labels
miles_label = Label(text="Miles")
miles_label.grid(row=0, column=2)

equal_label = Label(text="is equal to")
equal_label.grid(row=1, column=0)

result_label = Label(text="0 km")
result_label.grid(row=1, column=1)

km_label = Label(text="Km")
km_label.grid(row=1, column=2)

# Button
button = Button(text="Calculate", command=miles_to_km)
button.grid(row=2, column=1)

# Run the GUI
window.mainloop()
