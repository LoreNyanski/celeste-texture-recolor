import tkinter as tk
from PIL import Image


root = tk.Tk()
root.title("My App")
root.geometry("300x200")


def display_mapping(img: Image.Image, mapping_result):

    tk_img = tk.PhotoImage(img)

    tk.Label(root, text="First Name")
    entry = tk.Entry(root)

    entry.pack()



if __name__ == "__main__":
    dict_ref = {}
    display_mapping(Image.open("./assets/vanillaplus_047dc/Graphics/Atlases/Gameplay/cutscenes/payphone/badeline04.png"), dict_ref)

    root.mainloop()
