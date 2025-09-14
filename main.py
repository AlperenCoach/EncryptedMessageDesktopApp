from tkinter import *
from tkinter import filedialog
from tkinter import messagebox
import os




root = Tk()
root.title("Encrypt a Message")
root.minsize(400,800)

photo = PhotoImage(file="image.png")
photo = photo.subsample(2, 2)  
photo_label = Label(image=photo)
photo_label.pack()



def save_file():

    title = E1.get("1.0", "end-1c").strip()

    if not title:
        messagebox.showwarning("Uyarı", "Lütfen önce bir başlık girin!")
        return  

     # Şifre alanını al (Text widget kullanıldığı için "1.0", END)
    password = E3.get("1.0", "end-1c").strip()

    if not password:  # Eğer şifre boşsa
        messagebox.showwarning("Uyarı", "Lütfen önce bir şifre girin!")
        return  # kaydetme işlemini durdur

    # Şifre dolu ise dosya kaydetme işlemi
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        text_content = E2.get("1.0", "end-1c")
        with open(file_path, "w") as file:
            file.write(text_content)
        messagebox.showinfo("Başarılı", "Dosya kaydedildi.")


L1 = Label(root, text="Enter your title")
L1.pack( side = "top" ,pady=10)
E1 = Text(root, height=1,width = 40,bd = 10)
E1.pack(side = "top",pady=5)

L2 = Label(root, text="Enter your message")
L2.pack(side="top", pady=30)
E2 = Text(root, height=10,width=30, bd=10)
E2.pack(side="top", pady=5)

L3 = Label(root, text="Enter your password")
L3.pack( side = "top" ,pady=10)
E3 = Text(root, height=1,width = 40,bd = 10)
E3.pack(side = "top",pady=5)

b1 = Button(root, text = "Save & Encrypt", command = save_file)
b1.pack(side="bottom",pady=50)
b2 = Button(root, text = "Decrypt", command = "")
b2.pack(side="bottom",pady=5)





root.mainloop()