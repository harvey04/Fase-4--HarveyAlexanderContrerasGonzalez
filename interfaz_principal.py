import tkinter as tk
from tkinter import messagebox

from arbol_binario import ArbolBinarioBusqueda


class InterfazPrincipal(tk.Toplevel):

    def __init__(self):

        super().__init__()

        self.title("Árbol Binario de Búsqueda")
        self.geometry("900x700")
        self.config(bg="#f0f0f0")

        self.arbol = ArbolBinarioBusqueda()

        self.nodo_encontrado = None

        frame_superior = tk.Frame(
            self,
            bg="#f0f0f0"
        )

        frame_superior.pack(pady=10)

        lbl_valor = tk.Label(
            frame_superior,
            text="Valor:",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        )

        lbl_valor.grid(row=0, column=0, padx=5)

        self.entry_valor = tk.Entry(
            frame_superior,
            width=15,
            font=("Arial", 12)
        )

        self.entry_valor.grid(row=0, column=1, padx=5)

        btn_agregar = tk.Button(
            frame_superior,
            text="Agregar Nodo",
            command=self.agregar_nodo,
            bg="#4CAF50",
            fg="white",
            width=15
        )

        btn_agregar.grid(row=0, column=2, padx=5)

        btn_buscar = tk.Button(
            frame_superior,
            text="Buscar Nodo",
            command=self.buscar_nodo,
            bg="#2196F3",
            fg="white",
            width=15
        )

        btn_buscar.grid(row=0, column=3, padx=5)

        btn_limpiar = tk.Button(
            frame_superior,
            text="Limpiar",
            command=self.limpiar,
            bg="#FF9800",
            fg="white",
            width=15
        )

        btn_limpiar.grid(row=0, column=4, padx=5)

        btn_salir = tk.Button(
            frame_superior,
            text="Salir",
            command=self.destroy,
            bg="#F44336",
            fg="white",
            width=15
        )

        btn_salir.grid(row=0, column=5, padx=5)

        self.canvas = tk.Canvas(
            self,
            width=850,
            height=400,
            bg="white",
            bd=2,
            relief="solid"
        )

        self.canvas.pack(pady=20)

        frame_recorridos = tk.Frame(
            self,
            bg="#f0f0f0"
        )

        frame_recorridos.pack(pady=10)

        self.lbl_preorden = tk.Label(
            frame_recorridos,
            text="Preorden:",
            font=("Arial", 11),
            bg="#f0f0f0"
        )

        self.lbl_preorden.pack(anchor="w")

        self.lbl_inorden = tk.Label(
            frame_recorridos,
            text="Inorden:",
            font=("Arial", 11),
            bg="#f0f0f0"
        )

        self.lbl_inorden.pack(anchor="w")

        self.lbl_posorden = tk.Label(
            frame_recorridos,
            text="Posorden:",
            font=("Arial", 11),
            bg="#f0f0f0"
        )

        self.lbl_posorden.pack(anchor="w")

    def agregar_nodo(self):

        valor = self.entry_valor.get()

        try:

            valor = int(valor)

            self.arbol.insertar(valor)

            altura = self.arbol.altura(
                self.arbol.raiz
            )

            if altura > 4:

                messagebox.showerror(
                    "Error",
                    "No se permiten más de 4 niveles"
                )

                self.limpiar()

                return

            self.nodo_encontrado = None
            self.actualizar_recorridos()
            self.dibujar_arbol()
            self.entry_valor.delete(0, tk.END)

            messagebox.showinfo(
                "Correcto",
                "Nodo agregado correctamente"
            )

        except:

            messagebox.showerror(
                "Error",
                "Debe ingresar un número entero"
            )

    def buscar_nodo(self):
        valor = self.entry_valor.get()
        try:

            valor = int(valor)
            encontrado = self.arbol.buscar(valor)
            if encontrado:
                self.nodo_encontrado = valor
                self.dibujar_arbol()

                messagebox.showinfo(
                    "Búsqueda",
                    "Nodo encontrado"
                )

            else:

                self.nodo_encontrado = None
                messagebox.showwarning(
                    "Búsqueda",
                    "Nodo NO encontrado"
                )

        except:
            messagebox.showerror(
                "Error",
                "Ingrese un número válido"
            )

    def limpiar(self):

        self.arbol.raiz = None

        self.nodo_encontrado = None

        self.canvas.delete("all")

        self.lbl_preorden.config(text="Preorden:")
        self.lbl_inorden.config(text="Inorden:")
        self.lbl_posorden.config(text="Posorden:")

    def actualizar_recorridos(self):

        lista_inorden = []
        lista_preorden = []
        lista_posorden = []

        self.obtener_inorden(
            self.arbol.raiz,
            lista_inorden
        )
        self.obtener_preorden(
            self.arbol.raiz,
            lista_preorden
        )
        self.obtener_posorden(
            self.arbol.raiz,
            lista_posorden
        )
        self.lbl_inorden.config(
            text="Inorden: " + str(lista_inorden)
        )
        self.lbl_preorden.config(
            text="Preorden: " + str(lista_preorden)
        )
        self.lbl_posorden.config(
            text="Posorden: " + str(lista_posorden)
        )

    def obtener_inorden(self, nodo, lista):

        if nodo:
            self.obtener_inorden(
                nodo.izquierda,
                lista
            )
            lista.append(nodo.valor)
            self.obtener_inorden(
                nodo.derecha,
                lista
            )
    def obtener_preorden(self, nodo, lista):

        if nodo:
            lista.append(nodo.valor)

            self.obtener_preorden(
                nodo.izquierda,
                lista
            )
            self.obtener_preorden(
                nodo.derecha,
                lista
            )

    def obtener_posorden(self, nodo, lista):
        if nodo:
            self.obtener_posorden(
                nodo.izquierda,
                lista
            )
            self.obtener_posorden(
                nodo.derecha,
                lista
            )

            lista.append(nodo.valor)

    def dibujar_arbol(self):

        self.canvas.delete("all")

        self.dibujar_nodo(
            self.arbol.raiz,
            425,
            50,
            200
        )
    def dibujar_nodo(self, nodo, x, y, espacio):

        if nodo is None:
            return
        color = (
            "yellow"
            if nodo.valor == self.nodo_encontrado
            else "lightblue"
        )
        self.canvas.create_oval(
            x - 20,
            y - 20,
            x + 20,
            y + 20,
            fill=color,
            outline="black",
            width=2
        )
        self.canvas.create_text(
            x,
            y,
            text=str(nodo.valor),
            font=("Arial", 12, "bold")
        )
        if nodo.izquierda:

            nuevo_x = x - espacio
            nuevo_y = y + 80

            self.canvas.create_line(
                x,
                y + 20,
                nuevo_x,
                nuevo_y - 20,
                width=2
            )
            self.dibujar_nodo(
                nodo.izquierda,
                nuevo_x,
                nuevo_y,
                espacio // 2
            )
        if nodo.derecha:

            nuevo_x = x + espacio
            nuevo_y = y + 80

            self.canvas.create_line(
                x,
                y + 20,
                nuevo_x,
                nuevo_y - 20,
                width=2
            )
            self.dibujar_nodo(
                nodo.derecha,
                nuevo_x,
                nuevo_y,
                espacio // 2
            )