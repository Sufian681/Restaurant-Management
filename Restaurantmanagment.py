import tkinter as tk
from tkinter import ttk, messagebox

class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")
        self.menu_items = {
            "Burger": 5.99,
            "Pizza": 8.99,
            "Pasta": 7.99,
            "Salad": 4.99,
            "Soda": 1.99
        }

        self.exchange_rate = 82
        self.setup_background(root)

        # Create frame after background
        self.frame = ttk.Frame(root, padding="20")
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(self.frame,
                  text="Restaurant Order Management",
                  font=("Helvetica", 16)).grid(row=0, columnspan=2, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(self.frame, text=f"{item} (${price})",
                              font=("Arial", 12))
            label.grid(row=i, column=0, padx=10, pady=5, sticky=tk.W)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(self.frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        self.currency_var = tk.StringVar()
        ttk.Label(self.frame, text='Currency:', font=('Arial', 12)).grid(
            row=len(self.menu_items)+1, column=0, padx=10, pady=5, sticky=tk.W)

        currency_dropdown = ttk.Combobox(
            self.frame, textvariable=self.currency_var, values=('USD', 'INR'), state='readonly', width=18)
        currency_dropdown.grid(row=len(self.menu_items)+1, column=1, padx=10, pady=5)
        currency_dropdown.current(0)
        self.currency_var.trace('w', self.update_menu_prices)

        order_button = ttk.Button(self.frame, text="Place Order", command=self.place_order)
        order_button.grid(row=len(self.menu_items)+2, columnspan=2, pady=10)

    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()
        try:
            original_image = tk.PhotoImage(file="background.png")
            subsample_x = max(1, original_image.width() // bg_width)
            subsample_y = max(1, original_image.height() // bg_height)
            background_image = original_image.subsample(subsample_x, subsample_y)
            canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
            canvas.image = background_image  # Keep reference
        except Exception:
            pass  # If image not found, just skip

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "Rs" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1
        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} ({symbol}{price:.2f})")

    def place_order(self):
        total_cost = 0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "Rs" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == 'INR' else 1
        for item, entry in self.menu_quantities.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                if quantity > 0:
                    price = self.menu_items[item] * rate
                    item_cost = price * quantity
                    total_cost += item_cost
                    order_summary += f"{item} x {quantity} = {symbol}{item_cost:.2f}\n"
        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost:.2f}"
            messagebox.showinfo("Order Placed", order_summary)
        else:
            messagebox.showwarning("No Items", "Please select at least one item to place an order.")

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantOrderManagement(root)
    root.mainloop()