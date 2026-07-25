""" Write a python program to build a simple Personal Bio Form using Tkinter. The app will open a GUI window, arrange widgets in a neat form, accept user
details, and display the completed bio when the button is clicked. This activity helps you understand how Python can be used to create interactive desktop
applications. """

import tkinter as tk

window = tk.Tk()
window.title("Personal Bio Form")
window.geometry("500x500")
window.config(bg="red")

formFrame = tk.Frame(window, bg="White", padx=20, pady=20)
formFrame.grid(row=0, column=0, padx=30, pady=30)

titleLabel = tk.Label(
    formFrame,
    text="Personal Bio Form",
    font=("Arial", 16, "bold"),
    fg="White",
    width=25,
    bg="Black"
)

titleLabel.grid(row=0, column=0, columnspan=2, pady=10)

# Label Widgets 

nameLabel = tk.Label(formFrame, text="Name:", bg="white", font=("Arial", 11))
nameLabel.grid(row=1, column=0, sticky="w", pady=5)

ageLabel = tk.Label(formFrame, text="Age:", bg="white", font=("Arial", 11))
ageLabel.grid(row=2, column=0, sticky="w", pady=5)

hobbyLabel = tk.Label(formFrame, text="Hobby:", bg="white", font=("Arial", 11))
hobbyLabel.grid(row=3, column=0, sticky="w", pady=5)

aboutLabel = tk.Label(formFrame, text="About Me:", bg="white", font=("Arial", 11))
aboutLabel.grid(row=4, column=0, sticky="nw", pady=5)

# Entry & Text Widgets

nameEntry = tk.Entry(formFrame, width=30)
nameEntry.grid(row=1, column=1, pady=5)

ageEntry = tk.Entry(formFrame, width=30)
ageEntry.grid(row=2, column=1, pady=5)

hobbyEntry = tk.Entry(formFrame, width=30)
hobbyEntry.grid(row=3, column=1, pady=5)

aboutText = tk.Text(formFrame, width=23, height=5)
aboutText.grid(row=4, column=1, pady=5)

# Button Functions & Widgets
def showBio():
    name = nameEntry.get()
    age = ageEntry.get()
    hobby = hobbyEntry.get()
    about = aboutText.get("1.0", tk.END).strip()

    resultLabel.config(
        text="Hello, " + name + "!\n"
        "Age: " + age + "\n"
        "Hobby: " + hobby + "\n"
        "About: " + about
    )

submitBtn = tk.Button(
    formFrame,
    text="Show My Bio",
    fg = "White",
    bg="Black",
    font=("Arial", 14, "bold"),
    command=showBio
)

submitBtn.grid(row=5, column=0, columnspan=2, pady=15)

# Result Display

resultLabel = tk.Label(
    formFrame,
    text="Your bio will appear here.",
    bg="White",
    fg="black",
    width=35,
    height=5,
    wraplength=300,
    justify="left"
)
resultLabel.grid(row=6, column=0, columnspan=2, pady=10)

window.mainloop()