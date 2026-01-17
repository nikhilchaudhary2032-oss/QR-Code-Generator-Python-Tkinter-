import tkinter as tk
from tkinter import Entry, Label, Button, Canvas
import qrcode
from PIL import Image, ImageTk

class QRCodeGenerator:
    def __init__(self, master):
        self.master = master
        master.title("QR Code Generator")


        master.geometry("600x400")

        self.label = Label(master, text="Enter data:")
        self.label.pack()

        self.entry = Entry(master, width=40)
        self.entry.pack()

        self.generate_button = Button(master, text="Generate QR Code", command=self.generate_qr_code)
        self.generate_button.pack()

        self.qr_code_image = None
        self.qr_code_canvas = Canvas(master, width=300, height=300)
        self.qr_code_canvas.pack()

    def generate_qr_code(self):
        data = self.entry.get()
        if data:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(data)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white")


            img.save("qrcode.png")


            self.qr_code_image = ImageTk.PhotoImage(img)
            self.qr_code_canvas.delete("all")
            self.qr_code_canvas.create_image(150, 150, anchor=tk.CENTER, image=self.qr_code_image)

if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeGenerator(root)
    root.mainloop()
