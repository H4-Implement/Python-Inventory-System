# MAIN FILE (inventorySystem.py)
# Import necessary modules
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import *
from PIL import ImageTk,Image
import database

# Initialize main tkinter window
w=Tk()
w.title('Login')
w.configure(bg='#ff4f5a')
w.resizable(False, False)

# Center the window on the screen
window_width = 925
window_height = 500
screen_width = w.winfo_screenwidth()
screen_height = w.winfo_screenheight()
x_position = (screen_width - window_width) // 2
y_position = (screen_height - window_height) // 2
w.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

# Function to handle sign-in process
def signin():
    # Create sign-in window
    signin_win=Frame(w,width=925,height=500,bg='white')
    signin_win.place(x=0,y=0)
    f1=Frame(signin_win,width=350,height=350,bg='white')    
    f1.place(x=480,y=100)
    
    # Load and display image
    global img1
    img1 = ImageTk.PhotoImage(Image.open(r"C:\Users\Luis Cortez\Documents\PYTHON DEFENSE\img.png"))
    Label(signin_win,image=img1,border=0,bg='white').place(x=70,y=76)

    # Sign-in label
    l2=Label(signin_win,text="Inventory Sign in",fg='#ff4f5a',bg='white')
    l2.config(font=('Microsoft YaHei UI Light',18, 'bold'))
    l2.place(x=550,y=80)

    # Username entry
    e1 =Entry(f1,width=45,fg='black',border=0,bg='white')
    e1_label = Label(f1,text="Username:", bg='white')
    e1.config(font=('Microsoft YaHei UI Light',11, ))
    e1_label.config(font=('Microsoft YaHei UI Light',11))
    e1.place(x=120,y=60)
    e1_label.place(x=40,y=58)
    Frame(f1,width=198,height=1,bg='black').place(x=115,y=87)

    #------------------------------------------------------

    # Password entry
    e2 =Entry(f1,width=21,fg='black',border=0,bg='white',show='*')
    e2_label = Label(f1,text="Password:", bg='white')
    e2.config(font=('Microsoft YaHei UI Light',11, ))
    e2_label.config(font=('Microsoft YaHei UI Light',11))
    e2.place(x=120,y=130)
    e2_label.place(x=40,y=128)
    Frame(f1,width=198,height=1,bg='black').place(x=115,y=157)
    
    3
    
    
    #-------------------------------------------------
    # Sign-in command
    def signin_cmd():
        # Hardcoded username and password
        username = "admin"
        password = "admin123"
        if e1.get() == username and e2.get() == password:
            # Show success message and proceed to inventory application
            messagebox.showinfo(title="Login Success", message="You successfully logged in.")
            w.destroy()
            inventory_app = tk.Tk()
            InventorySystemGUI(inventory_app)
            inventory_app.mainloop()
        else:
            # Show error message for invalid login
            messagebox.showerror(title="Error", message="Invalid login.")


    #------------------------------------------------------
    # Sign-in button
    Button(f1,width=38,pady=7,text='Sign in',bg='#ff4f5a',fg='white',border=0,command=signin_cmd).place(x=45,y=204)
    
# Call the signin function to display the login screen
signin() 

# Create database table if not exists
database.create_table()

# Class for Inventory System GUI
class InventorySystemGUI:
    def __init__(self, root):
        # Initialize root window
        self.root = root
        self.root.title("Inventory System")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)  # Bind on_closing to the closing event

        # Center the window on the screen
        window_width = 800
        window_height = 450  # Adjust this as needed
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
        root.resizable(False, False)

        title_frame = tk.Frame(root, bg='#CCCCCC')
        title_frame.pack(fill='x', pady=10)

        title_label = tk.Label(root, text="Inventory Management System", font=("Arial", 22))
        title_label.pack(expand=True)
 
        # Search gui
        search_frame = tk.Frame(root)
        search_frame.pack(pady=15, padx=10)

        product_name_label = tk.Label(search_frame, text="Product Name:")
        product_name_label.grid(row=0, column=0, padx=(0, 5))

        self.product_name_entry = tk.Entry(search_frame, width=15)
        self.product_name_entry.grid(row=0, column=1, padx=(0, 5))

        item_no_label = tk.Label(search_frame, text="Item No.:")
        item_no_label.grid(row=0, column=2, padx=(0, 5))

        self.item_no_entry = tk.Entry(search_frame, width=15)
        self.item_no_entry.grid(row=0, column=3, padx=(0, 5))

        category_label = tk.Label(search_frame, text="Category:")
        category_label.grid(row=0, column=4, padx=(0, 5))

        self.category_var = tk.StringVar()
        category_options = ["All","BTS", "BLACKPINK", "EXO", "BGYO", "BINI", "HORI7ON", "TWICE", "ITZY"]
        self.category_dropdown = ttk.Combobox(search_frame, textvariable=self.category_var, values=category_options, state="readonly")
        self.category_dropdown.grid(row=0, column=5, padx=(0, 5))
        self.category_var.set("All")


        search_button = tk.Button(search_frame, text="Search", command=self.search_product)
        search_button.grid(row=0, column=6)

        show_all_button = tk.Button(search_frame, text="Show All Records", command=self.show_all_records)
        show_all_button.grid(row=0, column=7, padx=(10, 0))

        # Table headings
        columns = ("Item No.", "Product Name", "Category", "Quantity", "Price")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
        style = ttk.Style(root)
        style.theme_use("clam")
        

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=125, anchor=tk.CENTER)

        self.tree.pack(pady=20)

        # Bottom buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        add_button = tk.Button(button_frame, text="Add", command=self.show_add_item_window)
        add_button.grid(row=0, column=0, padx=10, pady=10)

        remove_button = tk.Button(button_frame, text="Remove", command=self.remove_product)
        remove_button.grid(row=0, column=1, padx=10, pady=10)

        edit_button = tk.Button(button_frame, text="Edit", command=self.edit_product)
        edit_button.grid(row=0, column=2, padx=10)

        self.show_all_records()

    # Method to search for products
    def search_product(self):
            search_text = self.product_name_entry.get()
            item_no_search = self.item_no_entry.get()
            category_search = self.category_var.get()

            filtered_items = database.search_items(search_text, item_no_search, category_search)

            for item in self.tree.get_children():
                self.tree.delete(item)

            for item in filtered_items:
                self.tree.insert("", "end", values=item)

            if not filtered_items:
                messagebox.showinfo("Search Results", "No matching items found.")

    # Method to display all records
    def show_all_records(self):
        all_items = database.show_all_records()

        for item in self.tree.get_children():
            self.tree.delete(item)

        for item in all_items:
            self.tree.insert("", "end", values=item)

    # Method to add a new item
    def add_item(self, item_data):
        database.add_item(item_data)
        self.show_all_records()
        
    # Method to display the window for adding a new item
    def show_add_item_window(self):
        add_item_window = AddItemWindow(self.root, self.add_item)

    # Method to remove a product
    def remove_product(self):
        selected_items = self.tree.selection()

        if not selected_items:
            messagebox.showerror("Error", "Please select a product to remove.")
            return
        
        confirmation = messagebox.askyesno("Confirmation", "Are you sure you want to remove the selected item?")
        if confirmation:
            for selected_item in selected_items:
                item_data = self.tree.item(selected_item)['values']
                database.remove_product(item_data[0])
                self.tree.delete(selected_item)
        else:
            return

    # Method to edit a product
    def edit_product(self):
        selected_items = self.tree.selection()

        if not selected_items:
            messagebox.showerror("Error", "Please select a product to edit.")
            return

        for selected_item in selected_items:
            item_data = self.tree.item(selected_item)['values']

            edit_window = EditItemWindow(self.root, item_data, self.update_item)

    # Method to update a product
    def update_item(self, item_no, new_item_data):
        database.update_item(item_no, new_item_data)
        selected_item = self.tree.selection()[0]
        self.tree.item(selected_item, values=new_item_data)

    # Method to handle window closing event
    def on_closing(self):
        confirmation = messagebox.askokcancel("Quit", "Are you sure you want to quit the program?")
        if confirmation:
            self.root.destroy()

# Class for adding a new item window
class AddItemWindow:
    def __init__(self, root, add_func):
        self.root = root
        self.add_func = add_func

        self.top = tk.Toplevel(root)
        self.top.title("Add Item")
        
        # Center the window on the screen
        window_width = 250
        window_height = 170  # Adjust this as needed
        screen_width = self.top.winfo_screenwidth()
        screen_height = self.top.winfo_screenheight()
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        self.top.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
        self.top.resizable(False, False)

        product_name_label = tk.Label(self.top, text="Product Name:")
        product_name_label.grid(row=0, column=0, padx=5, pady=5)
        self.product_name_entry = tk.Entry(self.top)
        self.product_name_entry.grid(row=0, column=1, padx=5, pady=5)

        category_label = tk.Label(self.top, text="Category:")
        category_label.grid(row=1, column=0, padx=5, pady=5)
        self.category_var = tk.StringVar()
        category_options = ["BTS", "BLACKPINK", "EXO", "BGYO", "BINI", "HORI7ON", "TWICE", "ITZY"]
        self.category_dropdown = ttk.Combobox(self.top, textvariable=self.category_var, values=category_options, state="readonly")
        self.category_dropdown.grid(row=1, column=1, padx=5, pady=5)

        quantity_label = tk.Label(self.top, text="Quantity:")
        quantity_label.grid(row=2, column=0, padx=5, pady=5)
        self.quantity_entry = tk.Entry(self.top)
        self.quantity_entry.grid(row=2, column=1, padx=5, pady=5)

        price_label = tk.Label(self.top, text="Price:")
        price_label.grid(row=3, column=0, padx=5, pady=5)
        self.price_entry = tk.Entry(self.top)
        self.price_entry.grid(row=3, column=1, padx=5, pady=5)

        add_button = tk.Button(self.top, text="Add", command=self.add_item)
        add_button.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

    # Method to add a new item
    def add_item(self):
        product_name = self.product_name_entry.get()
        category = self.category_var.get()
        quantity = self.quantity_entry.get()
        price = self.price_entry.get()

        if not all([product_name, category, quantity, price]):
            messagebox.showerror("Error", "Please fill all fields.")
            return

        if not quantity.isdigit():
            messagebox.showerror("Error", "Quantity must be a valid integer.")
            return

        try:
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Price must be a valid number.")
            return

        self.add_func((product_name, category, int(quantity), price))
        self.top.destroy()

# Class for editing an item window
class EditItemWindow:
    def __init__(self, root, item_data, update_func):
        self.root = root
        self.update_func = update_func
        self.item_data = item_data

        self.top = tk.Toplevel(root)
        self.top.title("Edit Item")
        
        # Center the window on the screen
        window_width = 250
        window_height = 193  # Adjust this as needed
        screen_width = self.top.winfo_screenwidth()
        screen_height = self.top.winfo_screenheight()
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        self.top.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
        self.top.resizable(False, False)

        # Labels and entries for item information
        item_no_label = tk.Label(self.top, text="Item No.:")
        item_no_label.grid(row=0, column=0, padx=5, pady=5)
        self.item_no_entry = tk.Entry(self.top, state='readonly')
        self.item_no_entry.grid(row=0, column=1, padx=5, pady=5)
        self.item_no_entry.insert(0, item_data[0])

        product_name_label = tk.Label(self.top, text="Product Name:")
        product_name_label.grid(row=1, column=0, padx=5, pady=5)
        self.product_name_entry = tk.Entry(self.top)
        self.product_name_entry.grid(row=1, column=1, padx=5, pady=5)
        self.product_name_entry.insert(0, item_data[1])

        category_label = tk.Label(self.top, text="Category:")
        category_label.grid(row=2, column=0, padx=5, pady=5)
        self.category_var = tk.StringVar()
        category_options = ["BTS", "BLACKPINK", "EXO", "BGYO", "BINI", "HORI7ON", "TWICE", "ITZY"]
        self.category_dropdown = ttk.Combobox(self.top, textvariable=self.category_var, values=category_options, state="readonly")
        self.category_dropdown.grid(row=2, column=1, padx=5, pady=5)
        self.category_var.set(item_data[2])

        quantity_label = tk.Label(self.top, text="Quantity:")
        quantity_label.grid(row=3, column=0, padx=5, pady=5)
        self.quantity_entry = tk.Entry(self.top)
        self.quantity_entry.grid(row=3, column=1, padx=5, pady=5)
        self.quantity_entry.insert(0, item_data[3])

        price_label = tk.Label(self.top, text="Price:")
        price_label.grid(row=4, column=0, padx=5, pady=5)
        self.price_entry = tk.Entry(self.top)
        self.price_entry.grid(row=4, column=1, padx=5, pady=5)
        self.price_entry.insert(0, item_data[4])

        update_button = tk.Button(self.top, text="Update", command=self.update_item)
        update_button.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

    # Method to update an item
    def update_item(self):
        product_name = self.product_name_entry.get()
        category = self.category_var.get()
        quantity = self.quantity_entry.get()
        price = self.price_entry.get()

        if not all([product_name, category, quantity, price]):
            messagebox.showerror("Error", "Please fill all fields.")
            return

        if not quantity.isdigit():
            messagebox.showerror("Error", "Quantity must be a valid integer.")
            return

        try:
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Price must be a valid number.")
            return

        new_item_data = (self.item_data[0], product_name, category, int(quantity), price)
        self.update_func(self.item_data[0], new_item_data)  # Pass both item_no and new_item_data to the update_func
        self.top.destroy()

w.mainloop()