import tkinter as Ventana
from tkinter import messagebox

class Formulario:
    def __init__(self):
        self.almacenamiento = []
        self.campos_entry = {}
        
    def iniciar_ventana(self):
        self.ventana_formulario = Ventana.Tk()
        self.ventana_formulario.title("Registro de Clientes")
        self.ventana_formulario.geometry("400x500")
        self.ventana_formulario.configure(bg="purple")
        return self.ventana_formulario

    def iniciar_preguntas(self):
        nombres_campos = ["Nombre", "Apellido", "ID", "Teléfono", "Correo"]
        
        for nombre in nombres_campos:
            label = Ventana.Label(self.ventana_formulario, text=f"Digite el {nombre}:", bg="red", fg="white")
            label.pack(pady=5)
            
            entry = Ventana.Entry(self.ventana_formulario)
            entry.pack(pady=5)
            self.campos_entry[nombre] = entry
            
        self.boton_enviar = Ventana.Button(
            self.ventana_formulario, 
            text="Guardar Cliente", 
            command=self.funcion_general_controladora,
            bg="blue", 
            fg="white"
        )
        self.boton_enviar.pack(pady=20)

        self.boton_limpiar = Ventana.Button(
            self.ventana_formulario, 
            text="Limpiar", 
            command=self.evento_borrar
        )
        self.boton_limpiar.pack()


    def validar_llenado(self):
        for nombre, entry in self.campos_entry.items():
            if not entry.get().strip():
                return False
        return True
    def capturar_datos(self):
        datos = {nombre: entry.get() for nombre, entry in self.campos_entry.items()}
        self.almacenamiento.append(datos)
        print(f"Datos guardados en el arreglo: {self.almacenamiento}")

    def evento_borrar(self):
        for entry in self.campos_entry.values():
            entry.delete(0, 'end')
        print("Campos borrados ...")

    def funcion_general_controladora(self):
        if self.validar_llenado():
            print("Validación: Campos válidos (llenos)")
            self.capturar_datos()
            messagebox.showinfo("Éxito", "Cliente guardado en el arreglo correctamente.")
            self.evento_borrar()
        else:
            print("Validación: Hay campos vacíos")
            messagebox.showwarning("Error", "Todos los campos deben estar diligenciados.")