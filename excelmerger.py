import os
import pandas as pd
import customtkinter as ctk
from tkinter import filedialog

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")


def merger():
   
    Value1_selected = Unit1.get()
    Value1_selected2 = index.get()
    
    file_paths = filedialog.askopenfilenames(title="Select excelfiles to merge",filetypes=[("Excel files","*.xlsx")])
    if not file_paths:
        return

    excel_files = list(file_paths)
    if Value1_selected == "Sorted":
        excel_files.sort()
   
    frames = []

    for file in excel_files:
        frames.append(pd.read_excel(file))

    combined = pd.concat(frames) #ez fuzi ossze
    file_path = filedialog.asksaveasfilename(defaultextension=".xlsx",filetypes=[("Excel fiels","*xlsx")],title="Save merged Excel file as ")

    if not file_path:
        return
    
    if Value1_selected2 =="No":
        combined.to_excel(file_path, index=False)

    elif Value1_selected2=="Yes":
        combined.to_excel(file_path)



win= ctk.CTk()
win.geometry("259x200")
win.title("Excel_merger")
win.resizable(False, False)




# Dropdown 1

Unit1 = ctk.StringVar(value="Sorting")
Unit1=ctk.CTkOptionMenu(win,variable=Unit1, values=["Sorted","Not sorted"],width=250,corner_radius=10,height=35)
Unit1.grid(row=0, column=2, padx=5, pady=10)

index = ctk.StringVar(value="Index")
index=ctk.CTkOptionMenu(win,variable=index,values=["Yes", "No"],width=250,corner_radius=10,height=35)
index.grid(row=1, column=2, padx=5, pady=8)


# Button
button=ctk.CTkButton(win, text="Merge", font=("Helvetica", 14),text_color="white", command=merger, fg_color="#206ca4", width=150,corner_radius=10,height=35)
button.grid(row=6, column=2, pady=30)

win.mainloop()
