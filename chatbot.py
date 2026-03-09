import tkinter as tk
from tkinter import scrolledtext
import json
import os

ARCHIVO_MEMORIA = "memoria.json"

def cargar_conocimiento():
    if os.path.exists(ARCHIVO_MEMORIA):
        with open(ARCHIVO_MEMORIA, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    return {
        "bebidas": "Manejamos Coca-Cola, Fanta y Sprite en envases de vidrio de 355 ml.",
        "precios": "La caja de Coca-Cola de 24 piezas cuesta 450 pesos. La de Fanta y Sprite cuesta 380 pesos.",
        "horarios": "Atendemos de lunes a viernes de 9:00 AM a 7:00 PM y sábados hasta las 2:00 PM."
    }

def guardar_conocimiento(datos):
    with open(ARCHIVO_MEMORIA, 'w', encoding='utf-8') as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

conocimiento = cargar_conocimiento()

def responder():
    usuario = entrada.get().lower().strip()
    if not usuario: return

    area_chat.config(state=tk.NORMAL)
    area_chat.insert(tk.END, f"Usted: {usuario}\n", "usuario_estilo")

    if usuario in ['fin', 'salir']:
        area_chat.insert(tk.END, "Punch: ¡Hasta luego!\n", "bot_estilo")
        ventana.after(1500, ventana.destroy)
        
    elif usuario in conocimiento:
        respuesta = conocimiento[usuario]
        area_chat.insert(tk.END, f"Punch: {respuesta}\n\n", "bot_estilo")
    else:
        area_chat.insert(tk.END, "Punch: No sé qué responder a eso. ¿Qué debería decir?\n", "bot_estilo")
        
        def guardar_nuevo_dato():
            nueva_rta = entrada.get().strip()
            if nueva_rta:
                conocimiento[usuario] = nueva_rta
                guardar_conocimiento(conocimiento)
                
                area_chat.config(state=tk.NORMAL)
                area_chat.insert(tk.END, "Punch: ¡Entendido! Ya aprendí qué decir.\n\n", "bot_estilo")
                area_chat.config(state=tk.DISABLED)
                
                entrada.delete(0, tk.END)
                boton_enviar.config(command=responder, text="ENVIAR", bg="red")
        
        boton_enviar.config(command=guardar_nuevo_dato, text="GUARDAR", bg="green")
        entrada.delete(0, tk.END)
        return

    area_chat.config(state=tk.DISABLED)
    area_chat.see(tk.END)
    entrada.delete(0, tk.END)

ventana = tk.Tk()
ventana.title("Distribuidora Punch - Chatbot")
ventana.geometry("480x600")
ventana.configure(bg="black")

titulo = tk.Label(ventana, text="CHATBOT: TIENDA DE BEBIDAS PUNCH", 
                 bg="black", fg="white", font=("Segoe UI", 14, "bold"))
titulo.pack(pady=20)

area_chat = scrolledtext.ScrolledText(ventana, state=tk.DISABLED, bg="gray10", 
                                     fg="white", font=("Segoe UI", 11), padx=15, pady=15)
area_chat.pack(padx=20, pady=5, fill=tk.BOTH, expand=True)

area_chat.tag_config("usuario_estilo", foreground="red", font=("Segoe UI", 11, "bold"))
area_chat.tag_config("bot_estilo", foreground="white")

entrada = tk.Entry(ventana, bg="gray20", fg="white", insertbackground="white", font=("Segoe UI", 12))
entrada.pack(padx=20, pady=15, fill=tk.X, ipady=8)
entrada.bind("<Return>", lambda e: boton_enviar.invoke())

boton_enviar = tk.Button(ventana, text="ENVIAR", command=responder, 
                        bg="red", fg="white", font=("Segoe UI", 10, "bold"), relief="flat")
boton_enviar.pack(pady=10)

area_chat.config(state=tk.NORMAL)
area_chat.insert(tk.END, "Punch: Hola, soy Punch.\n", "bot_estilo")
area_chat.insert(tk.END, "Punch: Pregunta por nuestras bebidas, precios y horarios.\n", "bot_estilo")
area_chat.insert(tk.END, "------------------------------------------\n\n", "bot_estilo")
area_chat.config(state=tk.DISABLED)

ventana.mainloop()