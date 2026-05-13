from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor ,Port
from pybricks.parameters import Button

hub = PrimeHub()
motor = Motor(Port.A)

while True:
    if Button.LEFT in hub.buttons.pressed():
        motor.run(500)
    if Button.RIGHT in hub.buttons.pressed():
        motor.run(-500)