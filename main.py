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
TRIGGER_DISTANCE = 150

# Set motor speeds
motor_1.set_velocity(MOTOR_SPEED, PERCENT)
motor_2.set_velocity(MOTOR_SPEED, PERCENT)
motor_3.set_velocity(MOTOR_SPEED, PERCENT)
motor_4.set_velocity(MOTOR_SPEED, PERCENT)
motor_5.set_velocity(MOTOR_SPEED, PERCENT)

# Open gate to drop 1 part, then quickly close to catch the next stacked part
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

# Sequence: 1 - 4 - 4 - 5 - 4 - 3 - 2 - 2
play_note(motor_1)   # We (1)
wait(0.3, SECONDS)

play_note(motor_4)   # wish (4)
wait(0.3, SECONDS)

play_note(motor_4)   # you (4)
wait(0.1, SECONDS)

play_note(motor_5)   # a (5)
wait(0.1, SECONDS)

play_note(motor_4)   # Mer- (4)
wait(0.1, SECONDS)

play_note(motor_3)   # -ry (3)
wait(0.1, SECONDS)

play_note(motor_2)   # Christ- (2)
wait(0.3, SECONDS)

play_note(motor_2)   # -mas (2)

# Finished
motor_1.stop()
motor_2.stop()
motor_3.stop()
motor_4.stop()
motor_5.stop()

brain.screen.clear_screen()
brain.screen.print("Song complete")
