import tkinter as tk


fenster = tk.Tk()
fenster.title("Begrüßungsfenster")
fenster.configure(bg="lightpink")
fenster.geometry("400x200")


name_eingabe = tk.Entry(fenster, font=("Helvetica", 14))
name_eingabe.pack(pady=10)


begruessung = tk.Label(fenster, text="", bg="pink", font=("Helvetica", 16))
begruessung.pack()


def name_anzeigen():
    name = name_eingabe.get()
    begruessung.config(text=f"Willkommen, {name}! 🌸")


knopf = tk.Button(fenster, text="Bestätigen", command=name_anzeigen)
knopf.pack(pady=10)


fenster.mainloop()
