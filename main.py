# main.py

import tkinter as tk
from contact_manager.gui import ContactManagerGUI

if __name__ == "__main__":
    # Create the main window
    root = tk.Tk()
    
    # Instantiate the GUI class, passing the root window
    app = ContactManagerGUI(root)
    
    # Start the Tkinter event loop
    root.mainloop()