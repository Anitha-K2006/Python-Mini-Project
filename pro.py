import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

prices = {
    "Coffee": 50,
    "Tea": 30,
    "Sandwich": 70,
    "Momos": 60,
    "Pizza (Veg)": 120,
    "Pizza (Egg)": 130,
    "Pizza (Paneer)": 140,
    "Pizza (Chicken)": 160,
    "Burger (Veg)": 80,
    "Burger (Egg)": 90,
    "Burger (Paneer)": 100,
    "Burger (Chicken)": 120,
    "Ice Cream (Vanilla)": 40,
    "Ice Cream (Chocolate)": 50,
    "Ice Cream (Strawberry)": 45,
    
    # Cake flavors
    "Cake (Black Forest)": 100,
    "Cake (White Forest)": 100,
    "Cake (Blackcurrant)": 110,
    "Cake (Vanilla)": 90,
    "Cake (Strawberry)": 90,
    "Cake (Chocolate)": 95,
    "Cake (Pista)": 105,
    "Cake (Butterscotch)": 100,
    "Cake (Red Velvet)": 120
}


class CafeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Café Management System")
        self.root.geometry("800x600")

        # Load and set background image
        bg_image = Image.open(r"C:\Users\Anitha\Desktop\Tkinter Library\cafe.jpg")  # Make sure this image exists in your project folder
        bg_image = bg_image.resize((800, 600))
        self.bg_photo = ImageTk.PhotoImage(bg_image)

        bg_label = tk.Label(self.root, image=self.bg_photo)
        bg_label.place(relwidth=1, relheight=1)

        self.orders = []

        # Create semi-transparent frame
        self.frame = tk.Frame(self.root, bg="#f2e6d9", bd=2, relief="ridge")
        self.frame.place(relx=0.2, rely=0.05, relwidth=0.6, relheight=0.9)

        # Title
        title = tk.Label(self.frame, text="Café Management", font=("Helvetica", 16, "bold"), bg="#f2e6d9")
        title.pack(pady=10)

        # Item selection
        tk.Label(self.frame, text="Select Item:", bg="#f2e6d9", font=("Helvetica", 12)).pack()
        self.item_var = tk.StringVar()
        self.item_menu = ttk.Combobox(self.frame, textvariable=self.item_var, values=list(prices.keys()))
        self.item_menu.set("Coffee")
        self.item_menu.pack(pady=5)

        # Quantity entry
        tk.Label(self.frame, text="Quantity:", bg="#f2e6d9", font=("Helvetica", 12)).pack()
        self.quantity_entry = tk.Entry(self.frame)
        self.quantity_entry.pack(pady=5)

        # Add Order button
        order_button = tk.Button(self.frame, text="Add to Order", command=self.add_order, bg="#4CAF50", fg="white", font=("Helvetica", 12))
        order_button.pack(pady=5)

        # Order Listbox (show added items)
        self.order_listbox = tk.Listbox(self.frame, width=35, height=8)
        self.order_listbox.pack(pady=5)

        # Generate Bill button
        bill_button = tk.Button(self.frame, text="Generate Bill", command=self.generate_bill, bg="#2196F3", fg="white", font=("Helvetica", 12))
        bill_button.pack(pady=5)

        # Result Text box (bill output)
        self.result_text = tk.Text(self.frame, height=10, width=35, state='disabled', bg="#fff8f0", font=("Helvetica", 10))
        self.result_text.pack(pady=5)

    def add_order(self):
        item = self.item_var.get()
        try:
            quantity = int(self.quantity_entry.get())
            if quantity <= 0:
                raise ValueError
            price = prices.get(item, 0)
            total = quantity * price
            self.orders.append((item, quantity, total))
            self.order_listbox.insert(tk.END, f"{item} x {quantity} = ₹{total}")
            self.quantity_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid quantity.")

    def generate_bill(self):
        if not self.orders:
            messagebox.showinfo("No Orders", "Please add some items to order first.")
            return

        total_bill = sum(order[2] for order in self.orders)
        bill_details = "Bill Details:\n"
        for item, qty, price in self.orders:
            bill_details += f"{item} x {qty} = ₹{price}\n"
        bill_details += f"\nTotal Bill: ₹{total_bill}"

        self.result_text.config(state='normal')
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, bill_details)
        self.result_text.config(state='disabled')

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
