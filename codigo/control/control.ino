// codigo/control/control.ino - Reaccion de actuador/indicador ante clasificacion o rechazo ('R')
const int PIN_INDICADOR = LED_BUILTIN;
const int PIN_ACTUADOR = 6; // Ajusta al pin PWM de tu servo o actuador si aplica

void ejecutarRechazo() {
  // Reaccion clara y distinta para pieza anomala / fuera de catalogo
  for (int i = 0; i < 6; i++) {
    digitalWrite(PIN_INDICADOR, HIGH);
    digitalWrite(PIN_ACTUADOR, HIGH);
    delay(80);
    digitalWrite(PIN_INDICADOR, LOW);
    digitalWrite(PIN_ACTUADOR, LOW);
    delay(80);
  }
  Serial.println("ACK:RECHAZO_R");
}

void ejecutarClase(char cmd) {
  switch (cmd) {
    case 'C': // Pieza chica
      digitalWrite(PIN_INDICADOR, HIGH);
      delay(200);
      digitalWrite(PIN_INDICADOR, LOW);
      Serial.println("ACK:CHICA_C");
      break;
    case 'M': // Pieza mediana
      digitalWrite(PIN_INDICADOR, HIGH);
      delay(500);
      digitalWrite(PIN_INDICADOR, LOW);
      Serial.println("ACK:MEDIANA_M");
      break;
    case 'G': // Pieza grande
      digitalWrite(PIN_INDICADOR, HIGH);
      delay(900);
      digitalWrite(PIN_INDICADOR, LOW);
      Serial.println("ACK:GRANDE_G");
      break;
    case 'R': // Anomalia -> rechazo
      ejecutarRechazo();
      break;
    default:
      break;
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_INDICADOR, OUTPUT);
  pinMode(PIN_ACTUADOR, OUTPUT);
  digitalWrite(PIN_INDICADOR, LOW);
  digitalWrite(PIN_ACTUADOR, LOW);
}

void loop() {
  if (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\n' || c == '\r' || c == ' ') {
      return;
    }
    ejecutarClase(toupper(c));
  }
}