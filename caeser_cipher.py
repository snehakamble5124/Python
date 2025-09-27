from tkinter import *
root= Tk()
root.title("cryptography")
root.geometry("400x400")

text="abcdefghijklmnopqrstuvwxyz"

def encrypt():
    ciphertext=''
    plaintext= text_entry.get()
    key=int(key_entry.get())
    for letter in plaintext:
        letter=letter.lower()
        if letter !=' ':
            index=text.find(letter)
            if index== -1:
              ciphertext=ciphertext+letter
            else:
              new_index=index+key
              if new_index>=26:
                new_index=new_index-26
              ciphertext=ciphertext+text[new_index]
    result_label.config(text=f"Encrypted code:{ciphertext}")

def decrypt():
    plaintext=''
    ciphertext= text_entry.get()
    key=int(key_entry.get())
    for letter in ciphertext:
        letter=letter.lower()
        if letter !=' ':
            index=text.find(letter)
            if index== -1:
             plaintext=plaintext+letter
            else:
              new_index=index-key
              if new_index<0:
                new_index=new_index+26
              plaintext=plaintext+text[new_index]
    result_label.config(text=f"Decrypted code: {plaintext}")

llabel =Label(root, text="CAESER CIPHER ALGORITHM TO ENCRYPT OR DECRYPT")
llabel.pack()

text_label =Label(root, text="Enter your text:")
text_label.pack()

text_entry =Entry(root, font=("Arial", 14))
text_entry.pack()

key_label =Label(root, text="Enter key (Shift value):")
key_label.pack()

key_entry =Entry(root, font=("Arial", 14))
key_entry.pack()

result_label = Label(root, text="")
result_label.pack()

encrypt_button =Button(root, text="Encrypt", font=("Arial", 14), command=encrypt)
encrypt_button.pack(pady=5)

decrypt_button = Button(root, text="Decrypt", font=("Arial", 14), command=decrypt)
decrypt_button.pack(pady=5)

root.mainloop()





