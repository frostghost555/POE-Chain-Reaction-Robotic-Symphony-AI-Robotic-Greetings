# VEX IQ (2nd gen) Xylophone Robot
# Paste below "# Begin project code"
# Devices must already be configured in VEXcode.

GATE_ANGLE = 45
MOTOR_SPEED = 30
NOTE_DELAY = 0.5
TRIGGER_DISTANCE = 300

# Set motor speeds
motor_1.set_velocity(MOTOR_SPEED, PERCENT)
motor_2.set_velocity(MOTOR_SPEED, PERCENT)
motor_3.set_velocity(MOTOR_SPEED, PERCENT)

# Release a bolt, then close its gate
def play_note(motor):
    motor.spin_for(FORWARD, GATE_ANGLE, DEGREES)
    wait(0.4, SECONDS)
    motor.spin_for(REVERSE, GATE_ANGLE, DEGREES)

# Wait for a hand or object in front of the Distance Sensor
while True:
    hand_detected = (
        distance_4.is_object_detected()
        and distance_4.object_distance(MM) < TRIGGER_DISTANCE
    )

    if hand_detected:
        break

    wait(0.03, SECONDS)

# Play three notes sequentially
play_note(motor_1)
wait(NOTE_DELAY, SECONDS)

play_note(motor_2)
wait(NOTE_DELAY, SECONDS)

play_note(motor_3)

# Finished
motor_1.stop()
motor_2.stop()
motor_3.stop()

brain.screen.print("Song complete")
