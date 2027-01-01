# --- 1. Prerequisites ---
msg_info_about = '''——————————————————————————————————————————————
about()
    - Displays information about the library, legal, and statistics.

'''

msg_info_glossary = '''——————————————————————————————————————————————
glossary()
    - Explains all modules and their uses. Or, explain just one specific module. Leave parameters blank for all modules and input a module of choice in quotes.

'''

msg_movement = '''——————————————————————————————————————————————
A collection of movement essentials and enhancements.

pairing_movement(pair, left_motor, right_motor)
    - Motor pairs for library essentials. Without calling, default is PAIR_1 with port.A and port.B.

move(degrees, steering, velocity, acceleration=750, deceleration=750)
    - A wrapper function that returns the parameters inputted in `motor_pair.move_for_degrees()` as degrees, steering, and velocity as required arguments while acceleration and deceleration are optional. Awaitable.

gyro_turn(turning_angle, steering, velocity)
    - Uses gyro to turn to a constant angle at various steering modes.

gyro_forward(distance, velocity)
    - Uses gyro with k-proportional gains to self-correct angular errors during linear movement going for a relative distance in degrees.

set_lqr_controller(k_pos, k_vel, min_speed)
    - (HEAVY DEVELOPMENT) Sets LQR gains for LQR related gyro movement.

lqr_turn(turning_angle, max_speed)
    - (HEAVY DEVELOPMENT) Uses gyro with an LQR algorithm to turn the robot providing acceleration and overshoot correction. Basically a better version of the simple gyro turn. Good for math nerds.

'''

msg_sequencer = '''——————————————————————————————————————————————
The Swiss Army knife of FLL and our signature catalyst. Uses a color sensor to identify and execute missions quickly from a mission dictionary.

add_instance(function, slot, color[constant])
    - Adds the specified function to the dictionary, assigning it a number to display and a color constant for the sequencer to detect.

settings(setting, value)
    - Modifies a characteristic that changes the sequencer interface and/or experience.

run(color_port)
    - The runtime for the sequencer. Takes a port to use as the receiving color sensor.

'''

msg_tools = '''——————————————————————————————————————————————
Miscellaneous functions.

show_gyro_angle(select_tuple)
    - Choose to display the gyro angle in degrees between yaw (0), pitch (1), or roll (2) in a container in the app.

'''

# --- 2. Functions ---
def about():
    print('''
    --- Impetus of SolarisLib: ---

    Following the success of the last ever FLL season, BIOGLOW, at Bellevue
    International School's Titan Robotics Club, a 4-year veteran freshmen started
    SolarisLib to commemorate the best of the best of FLL software over the years
    to archive and share with the world.

—— The boring stuff: ———————————————————————————————————————————————

    SolarisLib - Package, v.0.5
    Initial build © 2026 - Fastysoda. All rights reserved.

    MIT License

    Copyright (c) 2027 Fastysoda

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.

    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    SOFTWARE.


    ''')

def glossary(command = None):

    KNOWLEDGE_BASE = {
        'about':        msg_info_about,
        'glossary':    msg_info_glossary,
        'movement':    msg_movement,
        'sequencer':    msg_sequencer,
        'tools':        msg_tools
    }

    if command is None:
        print('Here is a list of all modules:')
        print()
        for name, description in KNOWLEDGE_BASE.items():
            print(name + ': ' + description)
        print('For reference, you may use this function as glossary( > specific-module < ) to search a specific module.')

    # If a specific module was given.
    else:
        clean_cmd = command.lower().strip()
        if clean_cmd in KNOWLEDGE_BASE:
            print(clean_cmd + ': ' + KNOWLEDGE_BASE[clean_cmd])
        else:
            print('Module `' + str(command) + '` not found.')
            print('If you feel lazy, you can return nothing for a full list.')
