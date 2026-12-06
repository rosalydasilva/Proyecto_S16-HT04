
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageOps
import numpy as np
import cv2
import tensorflow as tf
import os

# Cargar modelo entrenado
RUTA_MODELO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "modelo_mnist.keras"
)

modelo = tf.keras.models.load_model(RUTA_MODELO)

def preparar_imagen(imagen):
    imagen = ImageOps.grayscale(imagen)
    imagen = ImageOps.invert(imagen)
    imagen = imagen.resize((28, 28))

    arreglo = np.array(imagen).astype("float32") / 255.0
    arreglo = arreglo.reshape(1, 28, 28, 1)

    return arreglo

def reconocer_imagen(imagen):
    datos = preparar_imagen(imagen)
    prediccion = modelo.predict(datos, verbose=0)[0]

    digito = int(np.argmax(prediccion))
    confianza = float(np.max(prediccion)) * 100

    resultado.config(
        text=f"Digito reconocido: {digito}\n"
             f"Confianza: {confianza:.2f}%"
    )

def abrir_imagen():
    ruta = filedialog.askopenfilename(
        filetypes=[
            ("Imagenes", "*.png *.jpg *.jpeg *.bmp")
        ]
    )

    if not ruta:
        return

    imagen = Image.open(ruta)
    reconocer_imagen(imagen)

def capturar_webcam():
    camara = cv2.VideoCapture(0)

    if not camara.isOpened():
        messagebox.showerror(
            "Error",
            "No se pudo acceder a la webcam"
        )
        return

    messagebox.showinfo(
        "Webcam",
        "Presiona ESPACIO para capturar o ESC para cancelar."
    )

    while True:
        correcto, cuadro = camara.read()

        if not correcto:
            break

        cv2.imshow("Captura de digito - ESPACIO", cuadro)
        tecla = cv2.waitKey(1) & 0xFF

        if tecla == 32:
            captura = cuadro.copy()
            break

        if tecla == 27:
            captura = None
            break
    else:
        captura = None

    camara.release()
    cv2.destroyAllWindows()

    if captura is not None:
        imagen = Image.fromarray(
            cv2.cvtColor(captura, cv2.COLOR_BGR2RGB)
        )
        reconocer_imagen(imagen)

# Interfaz grafica
ventana = tk.Tk()
ventana.title("HT-04 - Reconocimiento de Digitos con IA")
ventana.geometry("480x330")
ventana.resizable(False, False)

titulo = tk.Label(
    ventana,
    text="RECONOCIMIENTO DE DIGITOS",
    font=("Arial", 17, "bold")
)
titulo.pack(pady=20)

descripcion = tk.Label(
    ventana,
    text="Modelo CNN entrenado con el conjunto MNIST",
    font=("Arial", 10)
)
descripcion.pack(pady=5)

boton_imagen = tk.Button(
    ventana,
    text="Seleccionar imagen",
    width=25,
    command=abrir_imagen
)
boton_imagen.pack(pady=10)

boton_webcam = tk.Button(
    ventana,
    text="Capturar desde webcam",
    width=25,
    command=capturar_webcam
)
boton_webcam.pack(pady=10)

resultado = tk.Label(
    ventana,
    text="Esperando una imagen...",
    font=("Arial", 14, "bold"),
    fg="green"
)
resultado.pack(pady=25)

ventana.mainloop()
