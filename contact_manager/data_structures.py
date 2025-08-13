# contact_manager/data_structures.py

class Contact:
    """Represents a single contact."""
    def __init__(self, contact_id, name, phone, email):
        self.contact_id = contact_id
        self.name = name
        self.phone = phone
        self.email = email

    def to_dict(self):
        """Converts the contact object to a dictionary for serialization."""
        return {
            "contact_id": self.contact_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }

    @staticmethod
    def from_dict(data):
        """Creates a Contact object from a dictionary."""
        return Contact(data['contact_id'], data['name'], data['phone'], data['email'])

class BSTNode:
    """Represents a node in the Binary Search Tree."""
    def __init__(self, contact):
        self.contact = contact
        self.left = None
        self.right = None

class BinarySearchTree:
    """Implements a Binary Search Tree for storing and retrieving contacts by name."""
    def __init__(self):
        self.root = None

    def insert(self, contact):
        if self.root is None:
            self.root = BSTNode(contact)
        else:
            self._insert_recursive(self.root, contact)

    def _insert_recursive(self, current_node, contact):
        if contact.name.lower() < current_node.contact.name.lower():
            if current_node.left is None:
                current_node.left = BSTNode(contact)
            else:
                self._insert_recursive(current_node.left, contact)
        else:
            if current_node.right is None:
                current_node.right = BSTNode(contact)
            else:
                self._insert_recursive(current_node.right, contact)

    def search(self, name):
        return self._search_recursive(self.root, name)

    def _search_recursive(self, current_node, name):
        if current_node is None or current_node.contact.name.lower() == name.lower():
            return current_node.contact if current_node else None
        if name.lower() < current_node.contact.name.lower():
            return self._search_recursive(current_node.left, name)
        else:
            return self._search_recursive(current_node.right, name)

    def in_order_traversal(self):
        contacts = []
        self._in_order_recursive(self.root, contacts)
        return contacts

    def _in_order_recursive(self, current_node, contacts):
        if current_node:
            self._in_order_recursive(current_node.left, contacts)
            contacts.append(current_node.contact)
            self._in_order_recursive(current_node.right, contacts)

    def delete(self, name):
        self.root = self._delete_recursive(self.root, name)

    def _delete_recursive(self, current_node, name):
        if current_node is None:
            return current_node
        if name.lower() < current_node.contact.name.lower():
            current_node.left = self._delete_recursive(current_node.left, name)
        elif name.lower() > current_node.contact.name.lower():
            current_node.right = self._delete_recursive(current_node.right, name)
        else:
            if current_node.left is None: return current_node.right
            elif current_node.right is None: return current_node.left
            temp_node = self._get_min_value_node(current_node.right)
            current_node.contact = temp_node.contact
            current_node.right = self._delete_recursive(current_node.right, temp_node.contact.name)
        return current_node

    def _get_min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current