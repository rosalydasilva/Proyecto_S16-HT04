# INFORME TÉCNICO – TAREA HT-04

## Integración de herramientas de Inteligencia Artificial en el desarrollo de software

### 1. Datos de identificación

- **Estudiante:** Rosaly Celeste Dasilva Yuimachi
- **Código o sección:** 28PIADS501
- **Instructor:** Arevalo Jesus Christian Alfredo
- **Carrera:** Ingeniería de Software con IA
- **Módulo:** Taller de Desarrollo de Aplicaciones con Machine Learning
- **Semestre:** V
- **Semana:** 16
- **Tarea:** HT-04

### 2. Objetivo

Integrar herramientas de inteligencia artificial en el desarrollo de software mediante OpenCV, TensorFlow Lite y TinyML, realizando procesamiento de imágenes, reconocimiento de dígitos y clasificación de movimientos simulados mediante datos de sensores inerciales.

### 3. Desarrollo de HO-08: OpenCV

Se utilizó la biblioteca OpenCV para realizar operaciones de procesamiento y análisis de imágenes mediante técnicas de visión artificial.

**Actividades realizadas:**

1. Creación de una imagen de prueba con figuras geométricas.
2. Conversión de imágenes a escala de grises.
3. Aplicación de filtros Gaussiano, mediano y bilateral.
4. Detección de bordes mediante el algoritmo Canny.
5. Aplicación de umbralización binaria y método Otsu.
6. Detección y análisis de contornos.
7. Detección de objetos verdes mediante el espacio de color HSV.
8. Detección de rostros mediante Haar Cascade.
9. Captura de imágenes desde la webcam.
10. Procesamiento de imágenes capturadas desde la webcam.

**Resultados obtenidos:**

- Se detectaron 14 contornos en la imagen geométrica.
- Se identificaron correctamente 3 objetos verdes mediante el espacio de color HSV.
- Se detectó un rostro en la imagen de prueba y uno en la captura de webcam.

Las evidencias generadas permitieron comprobar el funcionamiento de los filtros, la detección de bordes, la segmentación por color y el reconocimiento de rostros.

### 4. Desarrollo de HO-09: TensorFlow Lite

Se desarrolló una red neuronal convolucional (CNN) utilizando el conjunto de datos MNIST para reconocer dígitos manuscritos del 0 al 9.

**Arquitectura utilizada:**

- Capas convolucionales.
- Capas de agrupamiento MaxPooling.
- Capa Flatten.
- Capa densa de 128 neuronas.
- Capa Dropout para reducir el sobreajuste.
- Capa de salida de 10 clases.

**Entrenamiento:**

- Datos de entrenamiento: 60 000 imágenes.
- Datos de prueba: 10 000 imágenes.
- Épocas: 5.
- Precisión de evaluación: 98.94 %.

**Comparación de conversiones TensorFlow Lite:**

| Modelo | Tamaño (KB) | Precisión (%) | Tiempo promedio (ms) |
|---|---:|---:|---:|
| Float32 | 883.33 | 99.0 | 0.3907 |
| Dynamic Range | 228.07 | 98.9 | 0.6667 |
| Float16 | 445.11 | 99.0 | 0.8657 |
| INT8 | 230.70 | 98.9 | 0.7001 |

**Interpretación de resultados:**

Dynamic Range obtuvo el menor tamaño, con 228.07 KB. Float32 presentó el menor tiempo promedio de inferencia, con 0.3907 ms. Por su parte, INT8 redujo considerablemente el tamaño respecto a Float32, manteniendo una precisión cercana.

Los tiempos corresponden a mediciones realizadas en Google Colab y pueden variar según el equipo y las condiciones de ejecución.

**Aplicación de escritorio:**

Se desarrolló la aplicación `S16_HT04_App_Escritorio_Digitos.py`, que permite seleccionar una imagen o utilizar la webcam para reconocer un dígito manuscrito mediante el modelo TensorFlow Lite.

La aplicación fue ejecutada en Windows y se realizaron pruebas de reconocimiento mediante imágenes seleccionadas. En una de las pruebas se obtuvo una confianza de 75.22 %.

Además, se utilizó el botón «Capturar desde webcam» de la aplicación para probar la captura directa de imágenes desde la cámara. De esta manera, se comprobaron las dos opciones de entrada disponibles: selección de imágenes y captura desde webcam.

### 5. Desarrollo de HO-10: TinyML

Se generó un conjunto de datos sintéticos que simula lecturas de un sensor inercial IMU (unidad de medición inercial).

**Características del conjunto de datos:**

- Total de muestras: 900.
- Clases: quieto, golpe y flexión.
- Muestras por clase: 300.
- Lecturas por muestra: 119.
- Ejes por lectura: 6.
- Características por muestra: 714.

**División de los datos:**

- Entrenamiento: 60 % (540 muestras).
- Validación: 20 % (180 muestras).
- Prueba: 20 % (180 muestras).

Se entrenó una red neuronal durante 40 épocas para clasificar los tres tipos de movimientos simulados.

**Resultados de evaluación:**

- Precisión del modelo Keras: 100 %.
- Precisión del modelo INT8: 100 %.
- Tiempo promedio de inferencia INT8 medido en Colab: 0.0095 ms.
- Tamaño del modelo INT8: 51.93 KB.

El modelo entrenado se convirtió al formato TensorFlow Lite INT8 y se generó el archivo `model.h` para facilitar su integración en un entorno Arduino mediante TensorFlow Lite Micro.

También se generaron los siguientes archivos:

- `referencia_arduino.h`
- `escalador_imu.h`
- `S16_HT04_Gestos_TinyML.ino`

Los resultados de precisión corresponden al conjunto sintético utilizado durante el entrenamiento y la evaluación. Por lo tanto, no representan una validación con mediciones reales de sensores.

### 6. Simulación de gestos y LED

Se realizó una simulación lógica con seis muestras de prueba para comprobar la clasificación de movimientos y la respuesta de un LED.

**Resultados de la simulación:**

- Dos gestos quieto: LED apagado.
- Dos gestos golpe: LED encendido.
- Dos gestos flexión: LED encendido.

Los seis movimientos fueron clasificados correctamente durante la simulación.

La ejecución se realizó en Google Colab utilizando los datos sintéticos generados para el proyecto. No se efectuó una prueba física con una placa Arduino.

### 7. Consideraciones de Edge, Fog y Cloud

Durante el desarrollo se analizaron los conceptos de Edge Computing, Fog Computing y Cloud Computing y su aplicación en sistemas inteligentes.

- **Edge Computing:** permite ejecutar un modelo TinyML directamente en un dispositivo embebido cercano al sensor, procesando información localmente.
- **Fog Computing:** utiliza un dispositivo intermedio para procesar, filtrar o reunir información procedente de varios sensores.
- **Cloud Computing:** permite almacenar datos, entrenar modelos y realizar análisis más amplios utilizando recursos computacionales remotos.

Una Raspberry Pi puede funcionar como nodo intermedio para recopilar información, realizar procesamiento y comunicar resultados entre los dispositivos y la nube.

### 8. Evidencias gráficas del desarrollo

Las evidencias generadas durante las prácticas se almacenaron en la carpeta `salidas` del proyecto.

**HO-08 - OpenCV:**

- `imagen_prueba.png`: imagen original de prueba.
- `imagen_grises.png`: conversión a escala de grises.
- `filtro_gaussiano.png`, `filtro_mediano.png` y `filtro_bilateral.png`: resultados de filtrado.
- `deteccion_bordes.png`: detección de bordes con Canny.
- `contornos_corregidos.png`: identificación de contornos.
- `objetos_verdes.png`: detección de objetos por color HSV.
- `mascara_verde.png`: máscara utilizada para segmentar objetos verdes.
- `deteccion_rostros.png` y `rostros_webcam.png`: detección de rostros.
- `webcam_grises.png` y `webcam_bordes.png`: procesamiento de la captura de webcam.

**HO-09 - TensorFlow Lite:**

- `matriz_confusion_mnist.png`: evaluación de clasificación del modelo.
- `reconocimiento_digitos.png`: ejemplos de reconocimiento de dígitos.
- `comparacion_modelos_tflite.csv`: comparación de tamaños, precisión y tiempos de inferencia.

**HO-10 - TinyML:**

- `entrenamiento_tinyml.png`: evolución del entrenamiento.
- `matriz_confusion_tinyml.png`: resultados de clasificación de gestos.
- `simulacion_led_seis_gestos.png`: resultado de la simulación de gestos y LED.
- `simulacion_seis_gestos.csv`: registros de las seis pruebas simuladas.
- `dataset_tinyml_imu.csv`: conjunto de datos sintéticos utilizado para el entrenamiento.

### 9. Limitaciones y validaciones pendientes

- Los datos utilizados para TinyML fueron sintéticos y no proceden de mediciones reales de un sensor IMU.
- La precisión del 100 % corresponde al conjunto sintético de prueba y no garantiza el mismo desempeño en condiciones reales.
- La aplicación de escritorio fue ejecutada en Windows y se realizaron pruebas de reconocimiento mediante imágenes seleccionadas y captura directa desde la webcam utilizando el botón «Capturar desde webcam». Se comprobaron ambas opciones de entrada de imágenes de la aplicación.
- El programa Arduino generado es una plantilla de integración. Está pendiente comprobar su compilación, compatibilidad con TensorFlow Lite Micro y conexión con el sensor de la placa.
- No se realizó una prueba física con Arduino Nano 33 BLE Sense.
- El consumo total de memoria Flash y SRAM deberá comprobarse después de compilar e integrar el programa completo.

### 10. Consideraciones de hardware

La referencia de hardware considerada para el proyecto es Arduino Nano 33 BLE Sense, con un presupuesto indicado de 1 MB de memoria Flash y 256 KB de SRAM.

El archivo del modelo INT8 ocupa 51.93 KB. Sin embargo, el tamaño del archivo por sí solo no demuestra que el programa completo pueda ejecutarse dentro de los recursos disponibles de la placa.

Por ello, se debe verificar el consumo total de memoria Flash y SRAM al compilar e integrar TensorFlow Lite Micro, junto con las bibliotecas y el código de control del sensor.

### 11. Conclusiones

1. OpenCV permitió realizar operaciones de procesamiento, filtrado y detección de objetos y rostros mediante técnicas de visión artificial.
2. La red neuronal convolucional entrenada con MNIST alcanzó una precisión de evaluación de 98.94 % en el reconocimiento de dígitos manuscritos.
3. Las conversiones TensorFlow Lite permitieron reducir el tamaño de los modelos, manteniendo una precisión cercana a la versión Float32.
4. El modelo TinyML INT8 clasificó correctamente las 180 muestras de prueba del conjunto sintético utilizado.
5. Se generaron archivos de referencia para facilitar la integración del modelo en un entorno Arduino.
6. La simulación permitió comprobar el control lógico de un LED según el gesto clasificado.
7. La aplicación de escritorio permitió probar el reconocimiento de dígitos mediante selección de imágenes y captura desde webcam.
8. Los resultados de TinyML deben validarse posteriormente con datos reales de un sensor IMU y hardware físico para comprobar su comportamiento en condiciones reales.

### 12. Entregables

Como resultado del desarrollo de la tarea HT-04 se generaron los siguientes entregables:

- Notebook `S16_HT04_Herramientas_IA.ipynb`.
- Aplicación de escritorio `S16_HT04_App_Escritorio_Digitos.py`.
- Programa de referencia `S16_HT04_Gestos_TinyML.ino`.
- Modelos entrenados en formato Keras y TensorFlow Lite.
- Modelo de reconocimiento de dígitos INT8: `mnist_int8.tflite`.
- Modelo de clasificación de gestos INT8: `gestos.tflite`.
- Encabezados C/C++ para la integración del modelo TinyML.
- Conjunto de datos sintéticos IMU.
- Gráficos, matrices de confusión y tablas de resultados.
- Evidencias gráficas del procesamiento de imágenes, reconocimiento de dígitos y simulación de gestos.

**Fin del informe técnico – Tarea HT-04, Semana 16.**