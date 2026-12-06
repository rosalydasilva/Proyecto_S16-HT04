# Proyecto HT-04: Integración de herramientas de Inteligencia Artificial

## Semana 16 – Ingeniería de Software con IA

### 1. Datos de identificación

- **Estudiante:** Rosaly Celeste Dasilva Yuimachi
- **Código / sección:** 28PIADS501
- **Instructor:** Arevalo Jesus Christian Alfredo
- **Carrera:** Ingeniería de Software con IA
- **Módulo:** Taller de Desarrollo de Aplicaciones con Machine Learning
- **Semestre:** V
- **Semana:** 16
- **Tarea:** HT-04

---

## 2. Descripción del proyecto

Este proyecto desarrolla e integra tres herramientas de Inteligencia Artificial aplicadas al procesamiento de imágenes, reconocimiento de dígitos y clasificación de gestos mediante técnicas de Machine Learning y TinyML.

Se utilizan OpenCV, TensorFlow, TensorFlow Lite y herramientas de simulación para demostrar el funcionamiento de modelos de IA en aplicaciones de escritorio y dispositivos embebidos.

## 3. Objetivos

- Aplicar técnicas de procesamiento de imágenes con OpenCV.
- Entrenar y convertir modelos de aprendizaje profundo a TensorFlow Lite.
- Comparar modelos con diferentes técnicas de cuantización.
- Desarrollar un modelo TinyML para clasificar gestos.
- Simular la respuesta de un sistema de reconocimiento de gestos.

## 4. Herramientas y tecnologías

- Python
- Google Colab
- OpenCV
- TensorFlow y Keras
- TensorFlow Lite
- NumPy
- Matplotlib
- Pandas
- Scikit-learn
- Arduino IDE (código de referencia)

## 5. Desarrollo de las actividades

### HO-08: Procesamiento de imágenes con OpenCV

Se realizaron actividades de procesamiento y análisis de imágenes:

- Conversión a escala de grises.
- Filtros Gaussiano, mediano y bilateral.
- Detección de bordes con Canny.
- Umbralización binaria y método Otsu.
- Detección de contornos.
- Segmentación de objetos verdes mediante HSV.
- Detección de rostros con clasificadores Haar.
- Captura y procesamiento de imágenes desde webcam.

**Resultados obtenidos:**
- 14 contornos detectados.
- 3 objetos verdes identificados.
- Pruebas de detección de rostros con imágenes y webcam.

### HO-09: Implementación de TensorFlow Lite

Se desarrolló una red neuronal convolucional (CNN) para el reconocimiento de dígitos del conjunto de datos MNIST.

Actividades realizadas:

- Entrenamiento del modelo.
- Evaluación con datos de prueba.
- Conversión a TensorFlow Lite.
- Cuantización Float32, Dynamic Range, Float16 e INT8.
- Comparación de tamaño, precisión y tiempo de inferencia.
- Pruebas mediante una aplicación de escritorio con selección de imágenes y captura desde webcam.

**Resultado del modelo:** 98.94 % de precisión en la evaluación reportada.

### HO-10: Desarrollo de modelo TinyML

Se desarrolló un modelo de clasificación de gestos utilizando datos sintéticos de sensores IMU.

**Clases clasificadas:**
- Quieto.
- Golpe.
- Flexión.

**Características del entrenamiento:**
- 900 muestras sintéticas.
- 3 clases.
- 714 características por muestra.
- División de datos: 60 % entrenamiento, 20 % validación y 20 % prueba.
- Entrenamiento de 40 épocas.

**Resultados obtenidos:**
- Precisión reportada del modelo Keras: 100 %.
- Precisión reportada del modelo INT8: 100 %.
- Tamaño del modelo INT8: 51.93 KB.
- Tiempo de inferencia reportado: 0.0095 ms.

También se generaron archivos de referencia para la integración con Arduino.

## 6. Simulación de gestos

Se realizó una simulación de seis ejemplos de gestos para comprobar la clasificación del modelo y la respuesta de un LED:

- Quieto: LED apagado.
- Golpe: LED encendido.
- Flexión: LED encendido.

La simulación se realizó mediante software. No se utilizó una placa Arduino física.

## 7. Arquitectura Edge, Fog y Cloud

El proyecto presenta los siguientes conceptos:

- **Edge Computing:** procesamiento de datos cerca del dispositivo.
- **Fog Computing:** coordinación y procesamiento intermedio.
- **Cloud Computing:** almacenamiento y entrenamiento de modelos en la nube.

## 8. Estructura del proyecto

```text
Proyecto_HT04/
│
├── INFORME_HT04.pdf
├── INFORME_HT04.md
├── S16_HT04_Herramientas_IA.ipynb
├── S16_HT04_App_Escritorio_Digitos.py
├── S16_HT04_Gestos_TinyML.ino
├── modelo_mnist.keras
├── requirements_escritorio.txt
│
└── salidas/
    ├── modelos TensorFlow Lite
    ├── modelos TinyML
    ├── matrices de confusión
    ├── imágenes procesadas
    ├── resultados CSV
    ├── archivos de referencia Arduino
    └── evidencias de las pruebas
```

## 9. Instalación y ejecución

### Requisitos

- Python 3.10 o superior, compatible con las dependencias del proyecto.
- pip.
- Webcam para realizar las pruebas de captura.

### Crear entorno virtual

```bash
python -m venv .venv
```

### Activar en Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar dependencias de escritorio

```bash
pip install -r requirements_escritorio.txt
```

### Ejecutar la aplicación de reconocimiento de dígitos

```bash
python S16_HT04_App_Escritorio_Digitos.py --modelo .\salidas\mnist_int8.tflite
```

### Ejecutar el notebook

El notebook `S16_HT04_Herramientas_IA.ipynb` puede abrirse y ejecutarse en Google Colab o en un entorno compatible con Jupyter.

## 10. Limitaciones

- El conjunto de datos IMU utilizado para TinyML es sintético.
- No se realizaron pruebas con sensores físicos.
- No se utilizó una placa Arduino física.
- El código Arduino se entrega como referencia para una integración posterior.
- La compilación del firmware y la validación de memoria en hardware quedan pendientes.

## 11. Conclusiones

El desarrollo permitió aplicar herramientas de Inteligencia Artificial en tres áreas: procesamiento de imágenes, reconocimiento de dígitos y clasificación de gestos.

Se comprobó la utilidad de OpenCV para el análisis de imágenes, TensorFlow Lite para ejecutar modelos optimizados y TinyML para desarrollar modelos ligeros orientados a sistemas embebidos.

Las pruebas realizadas permitieron obtener resultados medibles y generar evidencias del desarrollo de las actividades HT-04.

## 12. Entregables

- Informe técnico en PDF.
- Informe en Markdown.
- Notebook de Google Colab.
- Aplicación de escritorio para reconocimiento de dígitos.
- Modelos Keras y TensorFlow Lite.
- Modelo TinyML y archivos de referencia Arduino.
- Dataset y resultados de simulación.
- Evidencias gráficas y archivos de salida.

---

**Proyecto académico – Semana 16 – Tarea HT-04**

**Ingeniería de Software con IA**