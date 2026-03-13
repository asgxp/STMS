import os
import time
import RPi.GPIO as GPIO

FAN_PIN = 17 #GPIO17 (ขา 11)
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(FAN_PIN, GPIO.OUT)

TEMP_ON = 55
TEMP_OFF = 45

fan_on = False

TEMP_FILE = "/sys/class/thermal/thermal_zone0/temp"

try:
  while True:
    if os.path.exists(TEMP_FILE):
            with open(TEMP_FILE, "r") as f:
                temp = int(f.read()) / 1000.0   # แปลงจาก millidegree เป็น °C
    else:
            print(f"Temperature file not found: {TEMP_FILE}", flush=True)
            temp = 0

    print(f"CPU Temp: {temp}°C", flush=True)

    if temp >= TEMP_ON and not fan_on:
      GPIO.output(FAN_PIN, GPIO.HIGH)
      fan_on = True
      print("Fan ON", flush=True)

    elif temp <= TEMP_OFF and fan_on:
      GPIO.output(FAN_PIN, GPIO.LOW)
      fan_on = False
      print("Fan OFF", flush=True)

    time.sleep(5)

except KeyboardInterrupt:
  GPIO.output(FAN_PIN, GPIO.LOW)
  GPIO.cleanup()
  print("Exit program", flush=True)
