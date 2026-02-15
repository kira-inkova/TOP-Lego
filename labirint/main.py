#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile


# This program requires LEGO EV3 MicroPython v2.0 or higher.
# Click "Open user guide" on the EV3 extension tab for more information.


# Create your objects here.
ev3 = EV3Brick()
# датчик рассторяния слева
ultra = UltrasonicSensor(Port.S1)
left_motor = Motor(Port.A)
right_motor = Motor(Port.C)

# Write your program here.
ev3.speaker.beep()
while True:
    # едем пока видим стену
    if ultrasonic_sensor.distance() < 100:
        left_motor.run(400)
        right_motor.run(400)
    else:
    # немного проедем вперед
      right_motor.run_angle(500, 360)
      left_motor.run_angle(500, 360)
    # поворачиваем налево
      right_motor.run_angle(500, 360)
      left_motor.run_angle(500, -360)