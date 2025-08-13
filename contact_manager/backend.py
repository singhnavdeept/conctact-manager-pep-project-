# contact_manager/backend.py

import json
import os
import uuid
from tkinter import messagebox
from .data_structures import Contact, BinarySearchTree

class ContactManager:
    """Manages the entire contact system, integrating all data structures."""
    def __init__(self, filename="contacts.json"):
        self.bst = BinarySearchTree()
        self.contacts_by_id = {}
        self.groups = {}
        self.filename = filename
        self.load_data()

    def add_contact(self, name, phone, email):
        if not name or not name.strip():
            return None, "Name cannot be empty."
        
        contact_id = str(uuid.uuid4())
        contact = Contact(contact_id, name, phone, email)
        
        self.bst.insert(contact)
        self.contacts_by_id[contact_id] = contact
        
        return contact, "Contact added successfully."

    def modify_contact(self, contact_id, new_name, new_phone, new_email):
        if contact_id not in self.contacts_by_id:
            return "Error! Contact ID not found."
        
        if not new_name or not new_name.strip():
            return "Error! Name cannot be empty."

        contact = self.contacts_by_id[contact_id]
        original_name = contact.name

        if original_name.lower() != new_name.lower():
            self.bst.delete(original_name)
            contact.name = new_name
            self.bst.insert(contact)
        
        contact.phone = new_phone
        contact.email = new_email
        
        return "Contact details updated."

    def delete_contact(self, contact_id):
        if contact_id not in self.contacts_by_id:
            return "Error! Contact ID not found."
            
        contact_to_delete = self.contacts_by_id[contact_id]
        
        self.bst.delete(contact_to_delete.name)
        del self.contacts_by_id[contact_id]
        
        for group_name in self.groups:
            if contact_id in self.groups[group_name]:
                self.groups[group_name].remove(contact_id)
                
        return f"Contact '{contact_to_delete.name}' has been deleted."

    def save_data(self):
        data_to_save = {
            "contacts": [contact.to_dict() for contact in self.contacts_by_id.values()],
            "groups": self.groups
        }
        try:
            with open(self.filename, 'w') as f:
                json.dump(data_to_save, f, indent=4)
            return "Data saved successfully."
        except IOError as e:
            return f"Error! Could not save data to file: {e}"

    def load_data(self):
        if not os.path.exists(self.filename):
            return "Info: No saved data file found. Starting fresh."
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                
                self.contacts_by_id = {c_data['contact_id']: Contact.from_dict(c_data) for c_data in data.get("contacts", [])}
                
                self.bst = BinarySearchTree()
                for contact in self.contacts_by_id.values():
                    self.bst.insert(contact)
                    
                self.groups = data.get("groups", {})
            return "Data loaded successfully."
        except (IOError, json.JSONDecodeError) as e:
            self.contacts_by_id = {}
            self.bst = BinarySearchTree()
            self.groups = {}
            messagebox.showerror("Loading Error", f"Could not load data from file: {e}. Starting fresh.")
            return f"Error loading data: {e}"