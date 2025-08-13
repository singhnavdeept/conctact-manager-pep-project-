
# contact_manager/gui.py

import tkinter as tk
from tkinter import ttk, messagebox
from .backend import ContactManager

class ContactManagerGUI:
    def __init__(self, root):
        self.manager = ContactManager()
        self.root = root
        self.root.title("Contact Management System")
        self.root.geometry("800x500")
        
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # --- Main Layout Frames ---
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

        # --- Left Frame: Contact List ---
        list_label = ttk.Label(left_frame, text="All Contacts", font=("Helvetica", 12, "bold"))
        list_label.pack(pady=(0, 5))
        
        self.contact_listbox = tk.Listbox(left_frame, height=15, font=("Helvetica", 11))
        self.contact_listbox.pack(fill=tk.BOTH, expand=True)
        self.contact_listbox.bind('<<ListboxSelect>>', self.on_contact_select)

        # --- Right Frame: Contact Details ---
        details_label = ttk.Label(right_frame, text="Contact Details", font=("Helvetica", 12, "bold"))
        details_label.pack(pady=(0, 10))

        self.details_frame = ttk.Frame(right_frame, padding="10", relief="groove")
        self.details_frame.pack(fill=tk.BOTH, expand=True)

        self.detail_widgets = {}
        fields = ["ID", "Name", "Phone", "Email"]
        for i, field in enumerate(fields):
            label = ttk.Label(self.details_frame, text=f"{field}:", font=("Helvetica", 10, "bold"))
            label.grid(row=i, column=0, sticky="w", pady=5, padx=5)
            
            entry = ttk.Entry(self.details_frame, state="readonly", font=("Helvetica", 10))
            entry.grid(row=i, column=1, sticky="ew", pady=5, padx=5)
            self.detail_widgets[field] = entry
        
        self.details_frame.grid_columnconfigure(1, weight=1)

        # --- Bottom Frame: Action Buttons ---
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        ttk.Button(button_frame, text="Add New", command=self.add_contact_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Modify Selected", command=self.modify_contact_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete Selected", command=self.delete_selected_contact).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Save Data", command=self.save_data).pack(side=tk.RIGHT, padx=5)

        # --- Status Bar ---
        self.status_var = tk.StringVar()
        self.status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W, padding=5)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # --- Initial Population ---
        self.refresh_contact_list()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.status_var.set(self.manager.load_data())

    def refresh_contact_list(self):
        self.contact_listbox.delete(0, tk.END)
        self.contacts = self.manager.bst.in_order_traversal()
        for contact in self.contacts:
            self.contact_listbox.insert(tk.END, contact.name)
        self.status_var.set(f"Ready. {len(self.contacts)} contacts loaded.")

    def on_contact_select(self, event):
        selection_indices = self.contact_listbox.curselection()
        if not selection_indices:
            return
        selected_index = selection_indices[0]
        selected_contact = self.contacts[selected_index]
        for field, widget in self.detail_widgets.items():
            widget.config(state="normal")
            widget.delete(0, tk.END)
            widget.insert(0, getattr(selected_contact, field.lower().replace(" ", "_")))
            widget.config(state="readonly")
        self.status_var.set(f"Selected: {selected_contact.name}")

    def clear_details(self):
        for widget in self.detail_widgets.values():
            widget.config(state="normal")
            widget.delete(0, tk.END)
            widget.config(state="readonly")
        self.status_var.set("Details cleared.")

    def add_contact_window(self):
        self.contact_form_window(None)

    def modify_contact_window(self):
        selection_indices = self.contact_listbox.curselection()
        if not selection_indices:
            messagebox.showwarning("Selection Error", "Please select a contact to modify.")
            return
        selected_contact = self.contacts[selection_indices[0]]
        self.contact_form_window(selected_contact)

    def contact_form_window(self, contact=None):
        form_window = tk.Toplevel(self.root)
        form_window.title("Add New Contact" if contact is None else "Modify Contact")
        
        fields = ["Name", "Phone", "Email"]
        entries = {}
        for i, field in enumerate(fields):
            ttk.Label(form_window, text=f"{field}:").grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = ttk.Entry(form_window, width=40)
            entry.grid(row=i, column=1, padx=10, pady=5)
            if contact:
                entry.insert(0, getattr(contact, field.lower()))
            entries[field] = entry

        def on_save():
            name = entries['Name'].get()
            phone = entries['Phone'].get()
            email = entries['Email'].get()
            
            if contact is None:
                _, message = self.manager.add_contact(name, phone, email)
            else:
                message = self.manager.modify_contact(contact.contact_id, name, phone, email)

            self.status_var.set(message)
            if "Error" not in message:
                self.refresh_contact_list()
                form_window.destroy()
            else:
                messagebox.showerror("Input Error", message)

        save_button = ttk.Button(form_window, text="Save", command=on_save)
        save_button.grid(row=len(fields), column=0, columnspan=2, pady=10)

    def delete_selected_contact(self):
        selection_indices = self.contact_listbox.curselection()
        if not selection_indices:
            messagebox.showwarning("Selection Error", "Please select a contact to delete.")
            return
        selected_contact = self.contacts[selection_indices[0]]
        if messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete {selected_contact.name}?"):
            message = self.manager.delete_contact(selected_contact.contact_id)
            self.status_var.set(message)
            self.clear_details()
            self.refresh_contact_list()

    def save_data(self):
        message = self.manager.save_data()
        self.status_var.set(message)
        messagebox.showinfo("Save Status", message)
    
    def on_closing(self):
        if messagebox.askyesno("Exit", "Do you want to save your changes before exiting?"):
            self.save_data()
        self.root.destroy()