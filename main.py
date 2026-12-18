from vex import *

brain = Brain()
motor_2 = Motor(Ports.PORT2)
motor_3 = Motor(Ports.PORT3)
motor_4 = Motor(Ports.PORT4)
distance_6 = Distance(Ports.PORT6)

GATE_ANGLE = 90
MOTOR_SPEED = 150
TRIGGER_DISTANCE = 150

motor_2.set_velocity(MOTOR_SPEED, PERCENT)
motor_3.set_velocity(MOTOR_SPEED, PERCENT)
motor_4.set_velocity(MOTOR_SPEED, PERCENT)

# Open gate to drop 1 marble, then quickly close to catch the next stacked marble
def play_note(motor):
    motor.spin_for(FORWARD, GATE_ANGLE, DEGREES)
    wait(0.12, SECONDS)
    motor.spin_for(REVERSE, GATE_ANGLE, DEGREES)

# Wait for trigger from Distance Sensor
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

# motor sequence for "We Wish you a Merry Christmas"
play_note(motor_4)   # We 
wait(0.3, SECONDS)

play_note(motor_3)   # wish 
wait(0.3, SECONDS)

play_note(motor_3)   # you 
wait(0.1, SECONDS)

play_note(motor_2)   # a 
wait(0.1, SECONDS)

play_note(motor_3)   # Mer-
wait(0.1, SECONDS)

play_note(motor_3)   # -ry 
wait(0.1, SECONDS)

play_note(motor_4)   # Christ- 
wait(0.3, SECONDS)

play_note(motor_4)   # -mas 

# Finished
motor_2.stop()
motor_3.stop()
motor_4.stop()

brain.screen.clear_screen()
brain.screen.print("Song complete")
