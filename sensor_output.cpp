#include <Arduino.h>
#include <math.h>
#include <Adafruit_BusIO_Register.h>
#include <Adafruit_I2CDevice.h>
#include <Adafruit_LPS35HW.h>
#include <Wire.h>
Adafruit_LPS35HW LPS35HW;


void setup() {
  Serial.begin(115200);
 while (!Serial) delay(1000);
 if (!LPS35HW.begin_I2C()) {
   Serial.println("Could not find a valid LPS33HW/LPS35HW sensor, check wiring!");
   delay(1000);
 }
 Serial.println("LPS33HW found!");
 LPS35HW.setDataRate(LPS35HW_RATE_10_HZ);
}

void loop() {
 float pressure_hPa = LPS35HW.readPressure();
 Serial.println(pressure_hPa);
}
