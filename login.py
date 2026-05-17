import tkinter as tk
from tkinter import messagebox
from interfaz_principal import InterfazPrincipal


class Login(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Fase 4 Árbol Binario")
        self.geometry("400x300")

        titulo = tk.Label(
            self,
            text="ÁRBOL BINARIO DE BÚSQUEDA",
            font=("Arial", 14, "bold")
        )
        titulo.pack(pady=10)
        estudiante = tk.Label(
            self,
            text="Harvey Alexander Contreras Gonzalez"
        )
        estudiante.pack()
        fecha = tk.Label(
            self,
            text="2026"
        )
        fecha.pack(pady=5)
        lbl_password = tk.Label(
            self,
            text="Contraseña"
        )
        lbl_password.pack(pady=10)
        self.entry_password = tk.Entry(
            self,
            show="*"
        )
        self.entry_password.pack()
        boton = tk.Button(
            self,
            text="Ingresar",
            command=self.validar
        )
        boton.pack(pady=20)

    def validar(self):

        password = self.entry_password.get()
        if password == "ARBOL":
            self.withdraw()
            ventana = InterfazPrincipal()
        else:
            messagebox.showerror(
                "Error",
                "Contraseña incorrecta"
            )