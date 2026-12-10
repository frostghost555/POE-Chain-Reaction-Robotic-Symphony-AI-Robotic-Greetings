from vex import *

# Brain and Motor configuration (Ports 1-5)
brain = Brain()
motor_1 = Motor(Ports.PORT1)
motor_2 = Motor(Ports.PORT2)
motor_3 = Motor(Ports.PORT3)
motor_4 = Motor(Ports.PORT4)
motor_5 = Motor(Ports.PORT5)

# Begin project code
GATE_ANGLE = 90
MOTOR_SPEED = 150
NOTE_DELAY = 0.1

# Set motor speeds
motor_1.set_velocity(MOTOR_SPEED, PERCENT)
motor_2.set_velocity(MOTOR_SPEED, PERCENT)
motor_3.set_velocity(MOTOR_SPEED, PERCENT)
motor_4.set_velocity(MOTOR_SPEED, PERCENT)
motor_5.set_velocity(MOTOR_SPEED, PERCENT)

# Release a bolt, then close its gate
def play_note(motor):
    motor.spin_for(FORWARD, GATE_ANGLE, DEGREES)
    #wait(0.4, SECONDS)
    #motor.spin_for(REVERSE, GATE_ANGLE, DEGREES)

# Brief countdown after pressing Run so your hands are out of the way
brain.screen.print("Starting in 2s...")
wait(2, SECONDS)
brain.screen.clear_screen()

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

brain.screen.print("Test complete")
