from app import display
from hub import motion_sensor

async def show_gyro_angle(select_tuple):
    try:
        display.text('Gyro: ' + str(motion_sensor.tilt_angles()[select_tuple] * -0.1) + '°')
    except:
        pass
