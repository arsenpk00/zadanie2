import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


def vypocitaj():
    try:
        N = int(entry_n.get())
        M = int(entry_m.get())

        if N < 1 or N > 300:
            messagebox.showerror("Chyba", "N musí byť medzi 1 a 300")
            return
        if M == 0:
            messagebox.showerror("Chyba", "M nesmie byť 0")
            return

        for row in tree.get_children():
            tree.delete(row)

        for i in range(1, N + 1):
            zostatok = i % M
            tree.insert("", "end", values=(i, zostatok))
    except ValueError:
        messagebox.showerror("Chyba", "Zadajte platné čísla")


root = tk.Tk()
root.title("Výpočet zostatku po delení")
root.geometry("450x400")
root.configure(bg="#fff8b3")  # Світло-жовтий фон

label_font = ("Arial", 12, "bold")
entry_font = ("Arial", 12)
btn_font = ("Arial", 12, "bold")

tk.Label(root, text="N:", bg="#fff8b3", font=label_font).grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_n = tk.Entry(root, font=entry_font, width=10)
entry_n.grid(row=0, column=1, padx=10, pady=10, sticky="w")

tk.Label(root, text="M:", bg="#fff8b3", font=label_font).grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_m = tk.Entry(root, font=entry_font, width=10)
entry_m.grid(row=1, column=1, padx=10, pady=10, sticky="w")

btn = tk.Button(root, text="Vypočítať", command=vypocitaj, font=btn_font, bg="#4caf50", fg="white", relief="raised")
btn.grid(row=2, column=0, columnspan=2, pady=15)

tree = ttk.Treeview(root, columns=("Cislo", "Zostatok"), show="headings", height=10)
tree.heading("Cislo", text="Číslo")
tree.heading("Zostatok", text="Zostatok")
tree.column("Cislo", width=100, anchor="center")
tree.column("Zostatok", width=100, anchor="center")
tree.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

smile_label = tk.Label(root, text="😊", font=("Arial", 30), bg="#fff8b3")
smile_label.grid(row=0, column=2, rowspan=4, padx=10)

style = ttk.Style()
style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#d9d9d9")
style.configure("Treeview", font=("Arial", 11), rowheight=25)

root.mainloop()
