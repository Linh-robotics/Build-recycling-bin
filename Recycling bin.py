import cv2
from inference_sdk import InferenceHTTPClient
from PIL import Image

from gpiozero import Servo # Imports the standard Raspberry Pi GPIO library
from time import sleep   # Imports sleep (aka wait or pause) into the program
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)

cam = cv2.VideoCapture(0)
cam.set(3,640)
cam.set(4,480)
# create an inference client
CLIENT = InferenceHTTPClient(
    api_url="https://detect.roboflow.com",
    api_key="3PClvaDDnJjY6QFrgXKC"
)
model_id = "recycling-bin-np8h2/3"

ret, frame = cam.read()
print('image taken')
cam.release()

convert = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
PIL_image = Image.fromarray(convert)
dictionary = CLIENT.infer(PIL_image, model_id)

for predictions in dictionary['predictions']:
    waste_type = predictions['class']
print('Prediction:', waste_type)


def initialInductive(pin):
  global GPIOpin 
  GPIOpin = pin
  GPIO.setmode(GPIO.BCM)
  GPIO.setup(GPIOpin,GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
  print("Finished Initiation")
  print(GPIOpin)

def detectMetal():
  if(GPIOpin != -1):
    state = GPIO.input(GPIOpin)
    if state:
      print("Metal Detected")
    else :
      print("Metal Not Detected")
  else:
    print("Please Initial Input Pin")

if __name__ == '__main__':
  pin = 17
  initialInductive(pin)
  while True:
    detectMetal()
    time.sleep(0.2)


servo=Servo(18)
servo.min()

while True:
   detectMetal()
# if state == 0 -> waste_type = "metal"


