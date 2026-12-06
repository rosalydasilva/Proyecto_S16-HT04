
/*
 PROYECTO HT-04 - TINYML
 Clasificacion de gestos mediante sensor IMU

 Placa objetivo: Arduino Nano 33 BLE Sense
 Modelo: TensorFlow Lite Micro INT8

 Clases:
 0 = quieto
 1 = golpe
 2 = flexion

 NOTA:
 Este sketch es una plantilla de integracion.
 Requiere instalar TensorFlow Lite Micro y la
 biblioteca IMU compatible con la revision de la placa.
*/

#include <Arduino.h>
#include "model.h"
#include "escalador_imu.h"
#include "referencia_arduino.h"

// TensorFlow Lite Micro
#include <TensorFlowLite.h>
#include "tensorflow/lite/micro/all_ops_resolver.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/schema/schema_generated.h"
#include "tensorflow/lite/micro/micro_error_reporter.h"

#define LED_GESTO LED_BUILTIN
#define NUM_CARACTERISTICAS 714
#define NUM_CLASES 3

// Memoria de trabajo para TensorFlow Lite Micro.
// Ajustar tras verificar el uso real de memoria.
constexpr int TENSOR_ARENA_SIZE = 96 * 1024;
alignas(16) uint8_t tensor_arena[TENSOR_ARENA_SIZE];

tflite::MicroErrorReporter micro_error_reporter;
tflite::ErrorReporter* error_reporter = &micro_error_reporter;

const tflite::Model* modelo = nullptr;
tflite::AllOpsResolver resolver;
tflite::MicroInterpreter* interprete = nullptr;

TfLiteTensor* entrada = nullptr;
TfLiteTensor* salida = nullptr;

const char* nombres_gestos[3] = {
  "quieto", "golpe", "flexion"
};

// Datos de entrada de demostracion.
// En el montaje fisico deben reemplazarse por
// 119 lecturas reales de acelerometro y giroscopio.
float datos_imu[714];

void prepararDatosDemostracion() {
  for (int i = 0; i < NUM_CARACTERISTICAS; i++) {
    datos_imu[i] = imu_media[i];
  }
}

void normalizarYCuantizar() {
  for (int i = 0; i < NUM_CARACTERISTICAS; i++) {
    float normalizado =
      (datos_imu[i] - imu_media[i]) / imu_desviacion[i];

    int8_t cuantizado = (int8_t)round(
      normalizado / entrada->params.scale
      + entrada->params.zero_point
    );

    entrada->data.int8[i] = cuantizado;
  }
}

void ejecutarClasificacion() {
  normalizarYCuantizar();

  if (interprete->Invoke() != kTfLiteOk) {
    Serial.println("Error al ejecutar el modelo");
    return;
  }

  int indice = 0;

  for (int i = 1; i < NUM_CLASES; i++) {
    if (salida->data.int8[i] > salida->data.int8[indice]) {
      indice = i;
    }
  }

  Serial.print("Gesto detectado: ");
  Serial.println(nombres_gestos[indice]);

  if (indice == 0) {
    digitalWrite(LED_GESTO, LOW);
    Serial.println("LED APAGADO");
  } else {
    digitalWrite(LED_GESTO, HIGH);
    Serial.println("LED ENCENDIDO");
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_GESTO, OUTPUT);
  digitalWrite(LED_GESTO, LOW);

  modelo = tflite::GetModel(gesture_model);

  if (modelo->version() != TFLITE_SCHEMA_VERSION) {
    Serial.println("Version del modelo incompatible");
    while (1);
  }

  static tflite::MicroInterpreter interprete_estatico(
    modelo,
    resolver,
    tensor_arena,
    TENSOR_ARENA_SIZE,
    error_reporter
  );

  interprete = &interprete_estatico;

  if (interprete->AllocateTensors() != kTfLiteOk) {
    Serial.println("Error al reservar memoria");
    while (1);
  }

  entrada = interprete->input(0);
  salida = interprete->output(0);

  if (entrada->type != kTfLiteInt8 ||
      salida->type != kTfLiteInt8) {
    Serial.println("El modelo no utiliza INT8");
    while (1);
  }

  Serial.println("Sistema TinyML iniciado");
  Serial.println("Clases: quieto, golpe y flexion");
}

void loop() {
  prepararDatosDemostracion();
  ejecutarClasificacion();
  delay(1000);
}
