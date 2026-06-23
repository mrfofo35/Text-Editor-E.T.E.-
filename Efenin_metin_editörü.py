import os 
import tkinter as tk
from tkinter import messagebox, filedialog

acik_dosya_yolu = None

def yeni_dosya(event=None):
    global acik_dosya_yolu
    mevcut_yazi = yazı_kutusu.get("1.0", tk.END).strip()
    if mevcut_yazi:
        cevap = messagebox.askyesno("Uyarı", "Yazı kutusunda kaydedilmemiş değişiklikler olabilir. Yine de yeni dosya açmak istiyor musunuz?")
        if not cevap:
            return           
    yazı_kutusu.delete("1.0", tk.END)
    acik_dosya_yolu = None 
def dosya_acma(event=None):
    global acik_dosya_yolu
    yol = filedialog.askopenfilename(
        filetypes=[("Metin Dosyaları", "*.txt"), ("Tüm Dosyalar", "*.*")]
    )    
    
    
    if not yol:
        return
        
    with open(yol, "r", encoding="utf-8") as dosya:
        icerik = dosya.read()   
    yazı_kutusu.delete("1.0", tk.END)
    yazı_kutusu.insert("1.0", icerik)
    
    acik_dosya_yolu = yol 
def dosya_kaydetme(event=None):
    global acik_dosya_yolu
    yol = filedialog.asksaveasfilename(
        defaultextension=".eç",
        filetypes=[("Metin dosyaları", "*.txt"), ("Tüm dosyalar", "*.*"), ("E.T.E dosyası", "*.eç*")]
    )
    
    
    if not yol:
        return
        
    icerik = yazı_kutusu.get("1.0", tk.END)
    with open(yol, "w", encoding="utf-8") as dosya:
        dosya.write(icerik)
        
    acik_dosya_yolu = yol 
    
    messagebox.showinfo("Başarılı", "Dosya başarıyla kaydedildi.")
def dosya_guncelleme(event=None):
    
    if not acik_dosya_yolu:
        messagebox.showwarning("Uyarı", "Güncellenecek açık bir dosya bulunamadı. Lütfen önce dosyayı kaydedin veya açın.")
        return

    icerik = yazı_kutusu.get("1.0", tk.END)
    with open(acik_dosya_yolu, "w", encoding="utf-8") as dosya:
        dosya.write(icerik)
        
    
    messagebox.showinfo("Başarılı", "Dosya başarıyla güncellendi.")

form = tk.Tk()
form.geometry("1000x700") 
form.title("E.T.E. (Efenin Text Editörü)")
form.configure(bg="#1b263b")

yazı_kutusu = tk.Text(form, height=30, width=120)
yazı_kutusu.pack(pady=20, padx=40)
yazı_kutusu.configure(bg="#EADDCA")

tus1 = tk.Button(form, text="(F1) Dosya aç", command=dosya_acma)
tus1.pack(side=tk.LEFT, padx=(40, 10), pady=10)
tus1.configure(bg="#0d1b2a", fg="#e0e1dd")

tus2 = tk.Button(form, text="(F2) Yeni Dosya", command=yeni_dosya)
tus2.pack(side=tk.LEFT, padx=10, pady=10)
tus2.configure(bg="#0d1b2a", fg="#e0e1dd")

tus3 = tk.Button(form, text="(F3) Kaydet", command=dosya_kaydetme)
tus3.pack(side=tk.LEFT, padx=10, pady=10)
tus3.configure(bg="#0d1b2a", fg="#e0e1dd")

tus4 = tk.Button(form, text="(F4) Güncelle", command=dosya_guncelleme)
tus4.pack(side=tk.LEFT, padx=10, pady=10)
tus4.configure(bg="#0d1b2a", fg="#e0e1dd")

form.bind('<F1>', dosya_acma)
form.bind('<F2>', yeni_dosya)
form.bind('<F3>', dosya_kaydetme)
form.bind('<F4>', dosya_guncelleme)

form.mainloop()