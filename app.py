import tkinter as tk
from PIL import Image, ImageTk
import qrcode
from tkinter import filedialog


#CREO LA VENTANA PRINCIPAL
ventana = tk.Tk() #crea la ventana
ventana.title("Generador de QR")
ventana.geometry("400x600")



imagen_qr = None #variable global para guardar la imagen generada y no perderla
image_PIL = None #guardo versión PIL asi la exporto

#Etiqueta de instrucciones
etiqueta = tk.Label(ventana, text = "Ingresá una URL:")#te pone el texto en la ventana
etiqueta.pack(pady = 10) #que tan separado de la parte de arriba lo quiero


#campo de texto donde el usuario escribe la url
campo_url = tk.Entry(ventana, width=40)
campo_url.pack(pady= 5)


#Label donde vamos a mostrar la imagen del qr
label_imagen = tk.Label(ventana)
label_imagen.pack(pady=10)



#funcion que se ejecuta cuando se aprieta el boton
def generar_qr():
    global imagen_qr, image_PIL #uso la variable global para guardar la imagen,necesario para modificar imagen

    url = campo_url.get()
    image_PIL = qrcode.make(url)
    imagen_qr = ImageTk.PhotoImage(image_PIL)#convierto la imagen para que tk pueda mostrarla

    label_imagen.config(image = imagen_qr) #actualizo label para mostrar imagen
    boton_guardar.pack(pady = 5) #muestro el boton cuando este generado el qr, no antes
    boton_limpiar.pack(pady=5)


def guardar_qr():
    #abro ventana para elegir donde guardar la imagen y con que nombre
    ruta = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")],
        title = "Guardar QR como..."
    )
    if ruta: #si el usuario no canceló
        image_PIL.save(ruta)


def limpiar_qr():
    campo_url.delete(0, tk.END) #borro todo el texto del campo
    label_imagen.config(image = "") #borro el qr de la pantalla
    boton_guardar.pack_forget() #oculta el boton de guardar
    boton_limpiar.pack_forget() #se oculta a si mismo el boton




#boton de generar
boton = tk.Button(ventana, text = "Generar QR", command = generar_qr)
boton.pack(pady=10)

#El boton empieza oculto y despues aparece luego de generar el qr
boton_guardar = tk.Button(ventana, text="Descargar QR", command=guardar_qr)

boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar_qr)

#INICIO EL LOOP PRINCIPAL(MANTIENE LA VENTANA ABIERTA)
ventana.mainloop()