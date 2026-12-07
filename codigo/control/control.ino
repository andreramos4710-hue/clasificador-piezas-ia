
#include <Servo.h>

// Semana 13 - Clasificador de colores
// Sensor TCR5000 y rechazo de anomalias

const int PIN_SENSOR = A0;
const int PIN_SERVO = 9;

const int POS_NEGRO = 45;
const int POS_ROJO = 90;
const int POS_BLANCO = 135;
const int POS_RECHAZO = 180;
const int POS_REPOSO = 90;

Servo servo;

void setup() {

  Serial.begin(115200);

  pinMode(PIN_SENSOR, INPUT);

  servo.attach(PIN_SERVO);
  servo.write(POS_REPOSO);
}

void loop() {

  // Leer sensor TCR5000

  int valor = analogRead(PIN_SENSOR);

  // Enviar lectura a Python

  Serial.println(valor);

  // Recibir comandos desde control.py

  while (Serial.available() > 0) {

    char orden = Serial.read();

    switch (orden) {

      case 'A':
        servo.write(POS_NEGRO);
        break;

      case 'B':
        servo.write(POS_ROJO);
        break;

      case 'C':
        servo.write(POS_BLANCO);
        break;

      case 'D':
        servo.write(POS_RECHAZO);
        break;

      case '0':
        servo.write(POS_REPOSO);
        break;
    }
  }

  // Intervalo de muestreo nominal de 100 Hz

  delay(10);
}


