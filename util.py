import os
import re
import tkinter as tk
from tkinter import messagebox
import face_recognition


def validate_username(username):
    """Check if username is valid and safe."""
    if not username or not username.strip():
        return False, "Username cannot be empty"
    
    username = username.strip()
    
    if len(username) < 2 or len(username) > 50:
        return False, "Username must be 2-50 characters"
    
    #check for dangerous characters
    if ".." in username or "/" in username or "\\" in username:
        return False, "Username cannot contain path characters"
    # 
    if not re.match(r'^[a-zA-Z0-9_\- ]+$', username):
        return False, "Username can only contain letters, numbers, spaces, hyphens, and underscores"
    
    return True, None


def get_button(window, text, color, command, fg='white'):
    button = tk.Button(window, text=text, activebackground="black",
                      activeforeground="white", fg=fg, bg=color,
                      command=command, height=2, width=20,
                      font=('Helvetica bold', 20))
    return button

def get_img_label(window):
    label = tk.Label(window)
    label.grid(column=0, row=0)
    return label

def get_text_label(window, text):
    label = tk.Label(window, text=text)
    label.config(font=("sans-serif", 21), justify="left")
    return label

def get_entry_text(window):
    inputtxt = tk.Text(window, height=1, width=10, font=("Arial", 32))
    return inputtxt

def msg_box(title, description):
    messagebox.showinfo(title, description)

def recognize(img, db_path):
    #get face from input image
    embeddings_unknown = face_recognition.face_encodings(img)
    if len(embeddings_unknown) == 0:
        return 'no_persons_found'
            
    embeddings_unknown = embeddings_unknown[0]
    
    #get all registered user images
    db_files = [f for f in os.listdir(db_path) if f.endswith('.jpg')]
    if not db_files:
        return 'unknown_person'
    
    #compare with each user
    for db_file in db_files:
        image_path = os.path.join(db_path, db_file)
        known_image = face_recognition.load_image_file(image_path)
        known_encodings = face_recognition.face_encodings(known_image)
        
        if len(known_encodings) == 0:
            continue
        
        #check if faces match
        match = face_recognition.compare_faces([known_encodings[0]], embeddings_unknown, tolerance=0.6)[0]
        
        if match:
            return db_file[:-4]  #return username without .jpg
    
    return 'unknown_person'
