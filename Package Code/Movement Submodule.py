# --- 1. Library Imports ---

from app import display
from hub import port, motion_sensor
import time, motor, motor_pair, runloop

# --- 2. Setup ---

# 2.1 Default LQR gains
k_pos = 8.78
k_vel = 0.75
min_speed = 45

# 2.2 Motor Pair defaults
motor_pair.pair(motor_pair.PAIR_1, port.A, port.B)
paired = motor_pair.PAIR_1 # default pair constant

# --- 3. Functions ---

def pairing_movement(pair, left_motor, right_motor):
    motor_pair.unpair(motor_pair.PAIR_1)
    motor_pair.unpair(motor_pair.PAIR_2)
    motor_pair.unpair(motor_pair.PAIR_3)
    global paired
    paired = pair
    motor_pair.pair(paired, left_motor, right_motor)
    return paired

def move(deg:int, ste:int, vel:int, accel=750, decel=750):
    return motor_pair.move_for_degrees(
        paired, deg, ste, velocity=vel,
        acceleration=accel, deceleration=decel
    )

async def show_gyro_angle(select_tuple):
    try:
        display.text('Gyro: ' + str(motion_sensor.tilt_angles()[select_tuple] * -0.1) + '°')
    except:
        pass

async def gyro_turn(turn:int, ste:int, vel:int):
    if turn > 0:
        motion_sensor.reset_yaw(0)
        await runloop.until(motion_sensor.stable)
        motor_pair.move(motor_pair.PAIR_1, ste, velocity=vel)
        while motion_sensor.tilt_angles()[0] * -0.1 < turn:
            pass
        motor_pair.stop(motor_pair.PAIR_1)
    if turn < 0:
        motion_sensor.reset_yaw(0)
        await runloop.until(motion_sensor.stable)
        motor_pair.move(motor_pair.PAIR_1, ste, velocity=vel)
        while motion_sensor.tilt_angles()[0] * -0.1 > turn:
            pass
        motor_pair.stop(motor_pair.PAIR_1)

def set_lqr_controller(k_pos_input, k_vel_input, min_speed_input):
    global k_pos, k_vel, min_speed

    k_pos = k_pos_input
    k_vel = k_vel_input
    min_speed = min_speed_input

async def lqr_turn(goal_deg, max_speed): # k_pos=8.78, k_vel=0.75, max_speed=450
    motion_sensor.reset_yaw(0)
    await runloop.sleep_ms(50)

    while True:

        yaw = motion_sensor.tilt_angles()[0] * -0.1
        rate = motion_sensor.angular_velocity(False)[2] * -0.1
        error = goal_deg - yaw

        # Margin of error, velocity tolerance threshold
        if abs(error) < 1.0 and abs(rate) < 2.0:
            break

        u = k_pos * error - k_vel * rate

        if 0 < u < min_speed:
            u = min_speed
        elif -min_speed < u < 0:
            u = -min_speed

        u = int(max(-max_speed, min(max_speed, u)))
        motor_pair.move_tank(motor_pair.PAIR_1, u, -u)

        await runloop.sleep_ms(10)

    motor_pair.stop(motor_pair.PAIR_1, stop=motor.BRAKE)

async def gyro_forward(dist, vel):
    motion_sensor.reset_yaw(0)
    motor.reset_relative_position(motor_pair.PAIR_1, 0)
    await runloop.until(motion_sensor.stable)

    direction = 1 if dist >= 0 else -1

    while abs(motor.relative_position(motor_pair.PAIR_1)) < abs(dist):
        error = motion_sensor.tilt_angles()[0] * -0.1
        correction = int(error * -2 * direction)
        # motor_pair.move(motor_pair.PAIR_1, correction, velocity=vel, acceleration=750)
        motor_pair.move(motor_pair.PAIR_1, correction, velocity=vel*direction)
        await runloop.sleep_ms(10)

    motor_pair.stop(motor_pair.PAIR_1, stop=motor.COAST)
