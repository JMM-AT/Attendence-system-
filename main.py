import tkinter as tk
import util
from PIL import Image, ImageTk
import cv2
import os
import datetime
import csv

class App:
    
    def __init__(self):
        self.main_window = tk.Tk()
        self.main_window.title("Face Recognition Attendance System")
        self.main_window.geometry("1000x520+170+50")
        
        self.login_bt = util.get_button(self.main_window, "login", "green", self.login)
        self.login_bt.place(x=650, y=300)
        
        self.register_bt = util.get_button(self.main_window, "register", "gray", self.register, "black")
        self.register_bt.place(x=650, y=400)
        
        self.webcam_label = util.get_img_label(self.main_window)
        self.webcam_label.place(x=10, y=0, height=500, width=700)
        
        self.db = './db'
        if not os.path.exists(self.db):
            os.mkdir(self.db)
            
        self.login_path = "./log.csv"
        self.add_webcam(self.webcam_label)
        
        
    def add_webcam(self, label):
        if 'cap' not in self.__dict__:
            self.cap = cv2.VideoCapture(0)
        self.label = label
        self.process_picture()
        

    def process_picture(self):
        ret, frame = self.cap.read()
        if ret:
            self.recent_cap = frame
            img = cv2.cvtColor(self.recent_cap, cv2.COLOR_BGR2RGB)
            self.recent_cap_pil = Image.fromarray(img)
            img2 = ImageTk.PhotoImage(image=self.recent_cap_pil)
            self.label.imageTk = img2
            self.label.configure(image=img2)
        self.label.after(20, self.process_picture)
        
    def start(self):
        self.main_window.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.main_window.mainloop()
    
    def on_closing(self):
        if hasattr(self, 'cap'):
            self.cap.release()
        self.main_window.destroy()
        
    def login(self):
        temp_img_path = "./.tmp.png"
        
        # Save current frame
        cv2.imwrite(temp_img_path, self.recent_cap)
        
        # Recognize face
        img = cv2.imread(temp_img_path)
        output = util.recognize(img, self.db)
        
        if output in ['unknown_person', 'no_persons_found']:
            util.msg_box("Login Failed", "Face not recognized. Please register or try again.")
        else:
            util.msg_box("Welcome!", f"Happy to see you, {output}!")
            # Log attendance
            with open(self.login_path, mode='a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([output, datetime.datetime.now()])
        
        # Clean up temp file (FIXED: was "/.tmp.png" before)
        if os.path.exists(temp_img_path):
            os.remove(temp_img_path)
    
    def register(self):
        self.register_window = tk.Toplevel(self.main_window)
        self.register_window.title("Register New User")
        self.register_window.geometry("1000x520+180+60")
        
        self.accept_bt = util.get_button(self.register_window, "Accept", "green", self.register_new_user)
        self.accept_bt.place(x=650, y=300)
        
        self.try_again_bt = util.get_button(self.register_window, "Try again", "red", self.try_again)
        self.try_again_bt.place(x=650, y=400)
        
        self.register_webcam_label = util.get_img_label(self.register_window)
        self.register_webcam_label.place(x=10, y=0, height=500, width=700)
        
        self.text_label = util.get_text_label(self.register_window, "Please enter\nyour name")
        self.text_label.place(x=750, y=70)
        
        self.user_name_input = util.get_entry_text(self.register_window)
        self.user_name_input.place(x=750, y=150)
        
        self.add_picture(self.register_webcam_label)
        
    def add_picture(self, label):
        img2 = ImageTk.PhotoImage(image=self.recent_cap_pil)
        label.imageTk = img2
        label.configure(image=img2)
        self.register_new_user_img = self.recent_cap.copy()
    
    def register_new_user(self):
        name = self.user_name_input.get(1.0, "end-1c").strip()
        
        # Validate username
        is_valid, error_message = util.validate_username(name)
        if not is_valid:
            util.msg_box("Invalid Username", error_message)
            return
        
        user_image_path = os.path.join(self.db, f"{name}.jpg")
        
        # Check if user already exists
        if os.path.exists(user_image_path):
            response = tk.messagebox.askyesno("User Exists", f"User '{name}' already exists. Overwrite?")
            if not response:
                return
        
        # Save user image
        cv2.imwrite(user_image_path, self.register_new_user_img)
        util.msg_box("Success", f"User '{name}' was registered successfully!")
        self.register_window.destroy()
    
    def try_again(self):
        self.register_window.destroy()
        
if __name__ == "__main__":
    app = App()
    app.start()