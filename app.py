
# import cv2
# import tkinter as tk
# from tkinter import Label, Button, messagebox
# from PIL import Image, ImageTk
# import os, time


# os.makedirs("accepted", exist_ok=True)
# os.makedirs("rejected", exist_ok=True)
# os.makedirs("Total Picture",exist_ok=True)


# cap = cv2.VideoCapture(
#     "rtsp://admin:Lgb@12345@192.168.54.177:554/Streaming/Channels/101",
#     cv2.CAP_FFMPEG
#     )




# cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)


# root = tk.Tk()
# root.title("Real-Time Camera ")



# video_frame = tk.Frame(root)
# video_frame.pack(fill="both", expand=True)

# control_frame = tk.Frame(root)
# control_frame.pack(fill="x", pady=10)


# video_label = Label(video_frame)
# video_label.pack(expand=True)

# status_label = Label(control_frame, text="Status: LIVE", font=("Arial", 12))
# status_label.pack()

# current_frame = None


# def update_frame():
#     global current_frame
#     ret, frame = cap.read()
#     if ret:
#         current_frame = frame.copy()

       
#         frame = cv2.resize(frame, (760, 420))

#         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         img = Image.fromarray(rgb)
#         imgtk = ImageTk.PhotoImage(img)

#         video_label.imgtk = imgtk
#         video_label.configure(image=imgtk)

#     video_label.after(10, update_frame)


# def capture_image():
#     if current_frame is None:
#         messagebox.showerror("Error", "No frame available")
#         return

#     is_ok = messagebox.askyesno(
#         "Inspection Result",
#         "Is this image OK?\n\nYES → Accepted\nNO → Rejected"
#     )

#     folder = "accepted" if is_ok else "rejected"
#     status = "ACCEPTED " if is_ok else "REJECTED "

#     filename = f"{folder}/img_{int(time.time())}.jpg"
#     cv2.imwrite(filename, current_frame)

#     status_label.config(text=f"Status: {status}")

# capture_btn = Button(
#     control_frame,
#     text="CAPTURE",
#     font=("Arial", 16),
#     width=25,
#     fg="white",
#     command=capture_image
# )
# capture_btn.pack(pady=10)


# def on_close():
#     cap.release()
#     root.destroy()

# root.protocol("WM_DELETE_WINDOW", on_close)


# update_frame()
# root.mainloop()



# import cv2
# import tkinter as tk
# from tkinter import Label, Button, messagebox
# from PIL import Image, ImageTk
# import os, time
# from urllib.parse import quote   
# from pyzbar import pyzbar

# emp_data=1000136515
# img = cv2.imread(r"C:\Users\v.hariharasudhan\Downloads\qr.png")
# detector = cv2.QRCodeDetector()
# data, bbox, _ = detector.detectAndDecode(img)
# os.makedirs("accepted", exist_ok=True)
# os.makedirs("rejected", exist_ok=True)
# os.makedirs("total_picture", exist_ok=True)
# if data:
    

#     username = "admin"
#     password = quote("Lgb@12345")  
#     ip = "192.168.54.177"

#     rtsp_url = f"rtsp://{username}:{password}@{ip}:554/Streaming/Channels/101"

#     cap = cv2.VideoCapture(rtsp_url, cv2.CAP_FFMPEG)
#     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)


#     root = tk.Tk()
#     root.title("Real-Time Camera")

#     video_frame = tk.Frame(root)
#     video_frame.pack(fill="both", expand=True)

#     control_frame = tk.Frame(root)
#     control_frame.pack(fill="x", pady=10)

#     video_label = Label(video_frame)
#     video_label.pack(expand=True)

#     status_label = Label(control_frame, text="Status: CONNECTING...", font=("Arial", 12))
#     status_label.pack()

#     current_frame = None

#     if not cap.isOpened():
#         status_label.config(text="Status: CAMERA DISCONNECTED ")
#         camera_ok = False
#     else:
#         camera_ok = True


#     def update_frame():
#         global current_frame, camera_ok

#         if not cap.isOpened():
#             status_label.config(text="Status: CAMERA DISCONNECTED ")
#             capture_btn.config(state="disabled")
#             video_label.after(1000, update_frame)
#             return

#         ret, frame = cap.read()

#         if not ret:
#             status_label.config(text="Status: NO VIDEO ")
#             capture_btn.config(state="disabled")

#         else:
#             camera_ok = True
#             capture_btn.config(state="normal")
#             status_label.config(text="Status: LIVE ")

#             current_frame = frame.copy()
#             frame = cv2.resize(frame, (760, 420))
#             rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#             img = Image.fromarray(rgb)
#             imgtk = ImageTk.PhotoImage(img)

#             video_label.imgtk = imgtk
#             video_label.configure(image=imgtk)

#         video_label.after(10, update_frame)


#     def capture_image():
#         if current_frame is None:
#             messagebox.showerror("Error", "No frame available")
#             return

#         is_ok = messagebox.askyesno(
#             "Inspection Result",
#             "Is this image OK?\n\nYES → Accepted\nNO → Rejected"
#         )

#         folder = "accepted" if is_ok else "rejected"
#         status = "ACCEPTED" if is_ok else "REJECTED"

#         filename = f"{folder}/img_{int(time.time())}.jpg"
#         cv2.imwrite(filename, current_frame)

#         status_label.config(text=f"Status: {status}")


#     capture_btn = Button(
#         control_frame,
#         text="CAPTURE",
#         font=("Arial", 16),
#         width=25,
#         fg="white",
#         command=capture_image,
#         state="disabled"  
#     )
#     capture_btn.pack(pady=10)


#     def on_close():
#         cap.release()
#         root.destroy()

# root.protocol("WM_DELETE_WINDOW", on_close)

# update_frame()
# root.mainloop()




















import cv2
import tkinter as tk
from tkinter import Label, Button, messagebox
from PIL import Image, ImageTk
import os, time
from urllib.parse import quote

EMPLOYEE_ID = "100013651"
QR_IMAGE_PATH = r"C:\Users\v.hariharasudhan\Downloads\qr.png"

USERNAME = "admin"
PASSWORD = quote("Lgb@12345")
IP = "192.168.54.177"

RTSP_URL = f"rtsp://{USERNAME}:{PASSWORD}@{IP}:554/Streaming/Channels/101"

# Create folders
os.makedirs("accepted", exist_ok=True)
os.makedirs("rejected", exist_ok=True)
os.makedirs("total_picture", exist_ok=True)

img = cv2.imread(QR_IMAGE_PATH)
detector = cv2.QRCodeDetector()
data, bbox, _ = detector.detectAndDecode(img)

# if not data:
#     messagebox.showerror("Access Denied", "QR Code not detected")
#     exit()

if data == EMPLOYEE_ID:
    messagebox.showerror("Access Denied", "Invalid QR Code")
    exit()

cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

root = tk.Tk()
root.title("Real-Time Camera Inspection")

video_frame = tk.Frame(root)
video_frame.pack(fill="both", expand=True)

control_frame = tk.Frame(root)
control_frame.pack(fill="x", pady=10)

video_label = Label(video_frame)
video_label.pack(expand=True)

status_label = Label(control_frame, text="Status: CONNECTING...", font=("Arial", 12))
status_label.pack()

current_frame = None

if not cap.isOpened():
    status_label.config(text="Status: CAMERA DISCONNECTED")

def update_frame():
    global current_frame

    if not cap.isOpened():
        status_label.config(text="Status: CAMERA DISCONNECTED")
        capture_btn.config(state="disabled")
        video_label.after(1000, update_frame)
        return

    ret, frame = cap.read()

    if not ret:
        status_label.config(text="Status: NO VIDEO")
        capture_btn.config(state="disabled")
    else:
        status_label.config(text="Status: LIVE")
        capture_btn.config(state="normal")

        current_frame = frame.copy()

        frame = cv2.resize(frame, (760, 420))
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(rgb)
        imgtk = ImageTk.PhotoImage(img)

        video_label.imgtk = imgtk
        video_label.configure(image=imgtk)

    video_label.after(10, update_frame)

def capture_image():
    if current_frame is None:
        messagebox.showerror("Error", "No frame available")
        return

    is_ok = messagebox.askyesno(
        "Inspection Result",
        "Is this image OK?\n\nYES → Accepted\nNO → Rejected"
    )

    folder = "accepted" if is_ok else "rejected"
    status = "ACCEPTED" if is_ok else "REJECTED"

    ts = int(time.time())
    cv2.imwrite(f"{folder}/img_{ts}.jpg", current_frame)
    cv2.imwrite(f"total_picture/img_{ts}.jpg", current_frame)

    status_label.config(text=f"Status: {status}")

capture_btn = Button(
    control_frame,
    text="CAPTURE",
    font=("Arial", 16),
    width=25,
    fg="white",
    bg="green",
    command=capture_image,
    state="disabled"
)
capture_btn.pack(pady=10)

def on_close():
    cap.release()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)

update_frame()
root.mainloop()
