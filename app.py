# import cv2
# import tkinter as tk
# from tkinter import Label, Button, messagebox, Toplevel
# from PIL import Image, ImageTk
# import os, time
# from urllib.parse import quote
# from openpyxl import Workbook, load_workbook
# from openpyxl.drawing.image import Image as XLImage


# EMPLOYEE_ID = "1000136515"
# USERNAME = "admin"
# PASSWORD = quote("Lgb@12345")
# IP = "192.168.54.177"
# RTSP_URL = f"rtsp://{USERNAME}:{PASSWORD}@{IP}:554/Streaming/Channels/101"

# EXCEL_FILE = "inspection_log.xlsx"
# popup_open = False

# os.makedirs("accepted", exist_ok=True)
# os.makedirs("rejected", exist_ok=True)
# os.makedirs("total_picture", exist_ok=True)


# if not os.path.exists(EXCEL_FILE):
#     wb = Workbook()
#     ws = wb.active
#     ws.append(["Employee ID","Employee name","Image", "Status", "Time" ])
#     ws.column_dimensions["C"].width = 28
#     wb.save(EXCEL_FILE)

# def log_to_excel_with_image(emp_id, status, image_path, qr_code):
#     wb = load_workbook(EXCEL_FILE)
#     ws = wb.active

#     row = ws.max_row + 1
#     ws.row_dimensions[row].height = 120

#     ws.cell(row=row, column=1, value=emp_id)
#     ws.cell(row=row, column=4, value=status)
#     ws.cell(row=row, column=5, value=time.strftime("%Y-%m-%d %H:%M:%S"))
#     ws.cell(row=row, column=6, value=qr_code)

#     img = XLImage(image_path)
#     img.width = 160
#     img.height = 100
#     ws.add_image(img, f"C{row}")

#     wb.save(EXCEL_FILE)

# def is_valid_qr(qr_code):
   
#     return qr_code==EMPLOYEE_ID
  


  


# def open_camera_preview(qr_code):
#     global cap, root, video_label, status_label, current_frame

#     cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)
#     cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

#     root = tk.Tk()
#     root.title("Inspection Camera System")

#     video_label = Label(root)
#     video_label.pack()

#     status_label = Label(root, text="Status: CONNECTING...", font=("Arial", 12))
#     status_label.pack(pady=5)

#     current_frame = None

#     def update_frame():
#         global current_frame

#         ret, frame = cap.read()
#         if not ret:
#             status_label.config(text="Status: NO VIDEO")
#             root.after(1000, update_frame)
#             return

#         status_label.config(text="Status: LIVE")
#         current_frame = frame.copy()

#         frame = cv2.resize(frame, (760, 420))
#         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         imgtk = ImageTk.PhotoImage(Image.fromarray(rgb))

#         video_label.imgtk = imgtk
#         video_label.configure(image=imgtk)

#         root.after(10, update_frame)

   
#     def decision_popup():
#         global popup_open
#         if current_frame is None or popup_open:
#             return

#         popup_open = True

#         popup = Toplevel(root)
#         popup.title("Inspection Result")
#         popup.geometry("420x170")
#         popup.grab_set()

#         Label(popup, text="Select Inspection Result", font=("Arial", 14)).pack(pady=10)

#         def close_popup():
#             global popup_open
#             popup_open = False
#             popup.destroy()

#         def save_result(status):
#             ts = int(time.time())
#             folder = "accepted" if status == "OK" else "rejected"

#             img_path = f"{folder}/img_{ts}.jpg"
#             total_path = f"total_picture/img_{ts}.jpg"

#             cv2.imwrite(img_path, current_frame)
#             cv2.imwrite(total_path, current_frame)

#             log_to_excel_with_image(EMPLOYEE_ID,img_path, status ,ts)
#             status_label.config(text=f"Status: {status}")

#             close_popup()

#         popup.protocol("WM_DELETE_WINDOW", close_popup)

#         btn_frame = tk.Frame(popup)
#         btn_frame.pack(pady=10)

#         Button(btn_frame, text="OK", bg="green", fg="white",
#                font=("Arial", 12), width=12,
#                command=lambda: save_result("OK")
#                ).grid(row=0, column=0, padx=10)

#         Button(btn_frame, text="NOT OK", bg="red", fg="white",
#                font=("Arial", 12), width=12,
#                command=lambda: save_result("NOT OK")
#                ).grid(row=0, column=1, padx=10)

#         Button(popup, text="Cancel", width=12,
#                command=close_popup).pack(pady=5)

   
#     Button(root, text="CAPTURE", font=("Arial", 16), width=20,
#            bg="blue", fg="white",
#            command=decision_popup
#            ).pack(pady=10)

    
#     def on_close():
#         if popup_open:
#             messagebox.showwarning(
#                 "Action Blocked",
#                 "Close inspection popup first"
#             )
#             return

#         cap.release()
#         root.destroy()

#     root.protocol("WM_DELETE_WINDOW", on_close)

#     update_frame()
#     root.mainloop()


# def start_qr_scan():
#     qr_code = ""

#     def key_press(event):
#         nonlocal qr_code
#         if event.keysym == "Return":
#             if is_valid_qr(qr_code):
#                 qr_window.destroy()
#                 open_camera_preview(qr_code)
#             else:
#                 messagebox.showerror("Invalid ", f"Invalid Employee Code  '{qr_code}'")
#                 qr_code = ""  # reset for next scan
#         else:
#             qr_code += event.char

#     qr_window = tk.Tk()
#     qr_window.title("QR Scan")
#     qr_window.geometry("400x200")

#     tk.Label(qr_window, text="Please scan your Employee code", font=("Arial", 16)).pack(pady=20)

#     qr_window.bind("<Key>", key_press)
#     qr_window.mainloop()


# if __name__ == "__main__":
#     start_qr_scan()






import cv2
import tkinter as tk
from tkinter import Label, Button, messagebox, Toplevel
from PIL import Image, ImageTk
import os
import time
from urllib.parse import quote
from openpyxl import Workbook, load_workbook
from openpyxl.drawing.image import Image as XLImage


EMPLOYEE_ID = "1000136515"
EMPLOYEE_NAME = "Hariharasudhan"

USERNAME = "admin"
PASSWORD = quote("Lgb@12345")
IP = "192.168.54.177"
RTSP_URL = f"rtsp://{USERNAME}:{PASSWORD}@{IP}:554/Streaming/Channels/101"

EXCEL_FILE = "inspection_log.xlsx"
popup_open = False

os.makedirs("accepted", exist_ok=True)
os.makedirs("rejected", exist_ok=True)
os.makedirs("total_picture", exist_ok=True)



if not os.path.exists(EXCEL_FILE):
    wb = Workbook()
    ws = wb.active
    ws.append([
        "Employee ID",
        "Employee Name",
        "Image",
        "Status",
        "Date",
        "Time"
    ])
    ws.column_dimensions["C"].width = 28
    wb.save(EXCEL_FILE)


def log_to_excel_with_image(emp_id, emp_name, image_path, status):
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active

    row = ws.max_row + 1
    ws.row_dimensions[row].height = 120

    now = time.localtime()
    date_str = time.strftime("%Y-%m-%d", now)
    time_str = time.strftime("%H:%M:%S", now)

    ws.cell(row=row, column=1, value=emp_id)
    ws.cell(row=row, column=2, value=emp_name)
    ws.cell(row=row, column=4, value=status)
    ws.cell(row=row, column=5, value=date_str)
    ws.cell(row=row, column=6, value=time_str)

    if os.path.exists(image_path):
        img = XLImage(image_path)
        img.width = 160
        img.height = 100
        ws.add_image(img, f"C{row}")

    wb.save(EXCEL_FILE)


def is_valid_qr(qr_code):
    return qr_code == EMPLOYEE_ID


def open_camera_preview(qr_code):
    global cap, root, video_label, status_label, current_frame, popup_open

    cap = cv2.VideoCapture(RTSP_URL, cv2.CAP_FFMPEG)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

    root = tk.Tk()
    root.title("Inspection Camera System")

    video_label = Label(root)
    video_label.pack()

    status_label = Label(root, text="Status: CONNECTING...", font=("Arial", 12))
    status_label.pack(pady=5)

    current_frame = None

    def update_frame():
        global current_frame
        ret, frame = cap.read()

        if not ret:
            status_label.config(text="Status: NO VIDEO")
            root.after(1000, update_frame)
            return

        status_label.config(text="Status: LIVE")
        current_frame = frame.copy()

        frame = cv2.resize(frame, (760, 420))
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        imgtk = ImageTk.PhotoImage(Image.fromarray(rgb))

        video_label.imgtk = imgtk
        video_label.configure(image=imgtk)

        root.after(10, update_frame)

  
    def decision_popup():
        global popup_open

        if current_frame is None or popup_open:
            return

        popup_open = True
        popup = Toplevel(root)
        popup.title("Inspection Result")
        popup.geometry("420x170")
        popup.grab_set()

        Label(popup, text="Select Inspection Result", font=("Arial", 14)).pack(pady=10)

        def close_popup():
            global popup_open
            popup_open = False
            popup.destroy()

        def save_result(status):
            ts = int(time.time())
            folder = "accepted" if status == "OK" else "rejected"

            img_path = f"{folder}/img_{ts}.jpg"
            total_path = f"total_picture/img_{ts}.jpg"

            cv2.imwrite(img_path, current_frame)
            cv2.imwrite(total_path, current_frame)

            log_to_excel_with_image(
                EMPLOYEE_ID,
                EMPLOYEE_NAME,
                img_path,
                status
            )

            status_label.config(text=f"Status: {status}")
            close_popup()

        popup.protocol("WM_DELETE_WINDOW", close_popup)

        btn_frame = tk.Frame(popup)
        btn_frame.pack(pady=10)

        Button(
            btn_frame, text="OK", bg="green", fg="white",
            font=("Arial", 12), width=12,
            command=lambda: save_result("OK")
        ).grid(row=0, column=0, padx=10)

        Button(
            btn_frame, text="NOT OK", bg="red", fg="white",
            font=("Arial", 12), width=12,
            command=lambda: save_result("NOT OK")
        ).grid(row=0, column=1, padx=10)

        Button(popup, text="Cancel", width=12, command=close_popup).pack(pady=5)

    Button(
        root, text="CAPTURE", font=("Arial", 16),
        width=20, bg="blue", fg="white",
        command=decision_popup
    ).pack(pady=10)

    def on_close():
        if popup_open:
            messagebox.showwarning("Action Blocked", "Close inspection popup first")
            return
        cap.release()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)

    update_frame()
    root.mainloop()


def start_qr_scan():
    qr_code = ""

    def key_press(event):
        nonlocal qr_code

        if event.keysym == "Return":
            if is_valid_qr(qr_code):
                qr_window.destroy()
                open_camera_preview(qr_code)
            else:
                messagebox.showerror("Invalid", f"Invalid Employee Code '{qr_code}'")
                qr_code = ""
        else:
            qr_code += event.char

    qr_window = tk.Tk()
    qr_window.title("QR Scan")
    qr_window.geometry("400x200")

    Label(
        qr_window,
        text="Please scan your Employee code",
        font=("Arial", 16)
    ).pack(pady=20)

    qr_window.bind("<Key>", key_press)
    qr_window.mainloop()

if __name__ == "__main__":
    start_qr_scan()
