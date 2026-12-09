
import mysql.connector
import tkinter as tk
from tkinter import messagebox

# 1. Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="os.getenv("DB_PASSWORD"),",
    database="MedicineDB"
)
cursor = conn.cursor()

# 2. Functions
def add_request():
    pid = entry_pid.get()
    mid = entry_mid.get()
    qty = entry_qty.get()
    # Removed the `date` variable as it's no longer needed
    if pid == "" or mid == "" or qty == "":
        messagebox.showerror("Error", "Please fill all fields!")
        return
    # The SQL query now only inserts PatientID, MedicineID, and Quantity
    query = "INSERT INTO Request (PatientID, MedicineID, Quantity, Status) VALUES (%s, %s, %s, 'Pending')"
    cursor.execute(query, (pid, mid, qty))
    conn.commit()
    messagebox.showinfo("Success", "Request added!")

def view_requests():
    # The view query remains the same
    cursor.execute("SELECT * FROM Request")
    rows = cursor.fetchall()
    text_output.delete("1.0", tk.END)
    for row in rows:
        text_output.insert(tk.END, str(row) + "\n")

# 3. UI Setup
root = tk.Tk()
root.title("Medicine Request System")

tk.Label(root, text="PatientID").pack()
entry_pid = tk.Entry(root)
entry_pid.pack()

tk.Label(root, text="MedicineID").pack()
entry_mid = tk.Entry(root)
entry_mid.pack()

tk.Label(root, text="Quantity").pack()
entry_qty = tk.Entry(root)
entry_qty.pack()

# Removed the UI elements for `RequestDate`
# tk.Label(root, text="RequestDate (YYYY-MM-DD)").pack()
# entry_date = tk.Entry(root)
# entry_date.pack()

tk.Button(root, text="Add Request", command=add_request).pack()
tk.Button(root, text="View Requests", command=view_requests).pack()

text_output = tk.Text(root, height=10, width=50)
text_output.pack()

root.mainloop()