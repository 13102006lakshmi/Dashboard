from tkinter import *

# Create window
root = Tk()
root.title("Dashboard")
root.geometry("300x200")

# Dashboard Labels
Label(root, text="SALES DASHBOARD", font=("Arial", 16, "bold")).pack(pady=10)

Label(root, text="Total Sales : 50000").pack(pady=5)
Label(root, text="Total Profit : 10000").pack(pady=5)
Label(root, text="Total Orders : 120").pack(pady=5)

# Run window
root.mainloop()