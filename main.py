from vex import *

# Brain, Motor (Ports 1-5), and Distance Sensor (Port 6) configuration
brain = Brain()
motor_1 = Motor(Ports.PORT1)
motor_2 = Motor(Ports.PORT2)
motor_3 = Motor(Ports.PORT3)
motor_4 = Motor(Ports.PORT4)
motor_5 = Motor(Ports.PORT5)
distance_6 = Distance(Ports.PORT6)

# Begin project code
GATE_ANGLE = 90
MOTOR_SPEED = 150
NOTE_DELAY = 0.1
TRIGGER_DISTANCE = 150

# Set motor speeds
motor_1.set_velocity(MOTOR_SPEED, PERCENT)
motor_2.set_velocity(MOTOR_SPEED, PERCENT)
motor_3.set_velocity(MOTOR_SPEED, PERCENT)
motor_4.set_velocity(MOTOR_SPEED, PERCENT)
motor_5.set_velocity(MOTOR_SPEED, PERCENT)

# Open the gate 90 degrees to drop the part onto the xylophone key
def play_note(motor):
    motor.spin_for(FORWARD, GATE_ANGLE, DEGREES)
    #wait(0.4, SECONDS)
    #motor.spin_for(REVERSE, GATE_ANGLE, DEGREES)

# Wait for a hand or previous robot in front of the Distance Sensor
brain.screen.print("Waiting for sensor...")
while True:
    if (
        distance_6.is_object_detected()
        and distance_6.object_distance(MM) < TRIGGER_DISTANCE
    ):
        break
    wait(0.03, SECONDS)

brain.screen.clear_screen()
brain.screen.print("Playing...")

# Play five notes sequentially
play_note(motor_1)
wait(NOTE_DELAY, SECONDS)

play_note(motor_2)
wait(NOTE_DELAY, SECONDS)

play_note(motor_3)
wait(NOTE_DELAY, SECONDS)

play_note(motor_4)
wait(NOTE_DELAY, SECONDS)

play_note(motor_5)

# Finished
motor_1.stop()
motor_2.stop()
motor_3.stop()
motor_4.stop()
motor_5.stop()

brain.screen.clear_screen()
brain.screen.print("Song complete")
