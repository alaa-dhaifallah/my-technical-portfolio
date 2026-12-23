int red = 8;
int yellow = 9;
int green = 10;

void setup() {
pinMode(red, OUTPUT);
pinMode(yellow, OUTPUT);
pinMode(green, OUTPUT);

Serial.begin(9600);
}

void loop() {
if (Serial.available() > 0) {
char command = Serial.read();

digitalWrite(red, LOW);
digitalWrite(yellow, LOW);
digitalWrite(green, LOW);

if (command == '1') {
  digitalWrite(red, HIGH);
}
else if (command == '2') {
  digitalWrite(yellow, HIGH);
}
else if (command == '3') {
  digitalWrite(green, HIGH);
}
}
}
