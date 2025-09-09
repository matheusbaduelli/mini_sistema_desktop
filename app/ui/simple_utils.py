import tkinter as tk
from tkinter import messagebox

def show_info(msg):
    messagebox.showinfo('Info', msg)

def show_error(msg):
    messagebox.showerror('Erro', msg)
