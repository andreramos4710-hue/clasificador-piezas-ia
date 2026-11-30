
// PRACTICA 2 - SENSORES Y ACTUADORES
// Control de dos motores DC de 12V
// Mediante transistores 2N2222A
// Sin puente H

int motor1 = 8;
int motor2 = 9;

void setup() {
  pinMode(motor1, OUTPUT);
  pinMode(motor2, OUTPUT);

  digitalWrite(motor1, LOW);
  digitalWrite(motor2, LOW);
}

void loop() {

  // Encender motor 1 y motor 2
  digitalWrite(motor1, HIGH);
  digitalWrite(motor2, HIGH);

  delay(3000);

  // Apagar ambos motores
  digitalWrite(motor1, LOW);
  digitalWrite(motor2, LOW);

  delay(2000);
}


