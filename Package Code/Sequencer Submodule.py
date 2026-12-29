# --- 1. Library Imports ---

from hub import light_matrix, light, sound, button, port
import runloop, color, time, motor
import color_sensor

# --- 2. Prerequisite Settings ---

# 2.1 Optional Settings (normal during execution by default) using setting() function
allow_sfx = False    # Allow sound effects (Boolean)
orientation = 0      # Set light matrix orientation (Integer)

# 2.2 Initialize Sequencer Dictionary
MISSION_MAP = {}

# --- 3. Functions ---

# 3.1 Passive Functions
# 3.1.1 Add Instance - Adds the specified function to the dictionary, assigning it a number to display and a color constant to detect.
def add_instance(function, slot, color_constant):

    MISSION_MAP[color_constant] = {
        'number': str(slot),
        'run_slot': function
    }

# 3.1.2 Settings - Modifies a characteristic that changes the sequencer interface and/or experience.
def settings(setting, value):
    global allow_sfx, orientation

    # Allow sound effects (Boolean)
    if setting == 'allow_sfx':
        if value:
            print('Sound effects are enabled.')
            allow_sfx = True
        else:
            print('Sound effects are disabled (default).')
            allow_sfx = False

    # Set light matrix orientation (Integer)
    if setting == 'orientation' and value is not None:
        light_matrix.set_orientation(value)
        print('The light matrix orientation was set to the ' + str(value) + ' preset.')

# 3.2 Active Function Run - Runs the sequencer, taking into account the added instances and settings.
def run(color_port_input:int):

    # 3.2.1 Initialize 'Abort' error condition for left button failsafe.
    class Abort(Exception):
        pass

    is_running = False

    def abort_procedure(): # Stops motors and reverts to search loop.
        stop_ports = [port.A, port.B, port.C, port.D, port.E, port.F]

        for stop_port in stop_ports:
            motor.stop(stop_port)

    # 3.2.2 Sound effects
    sfx_hithere = [(1047, 100), (1047, 100), (1319, 100), (1568, 300), (1319, 100), (1568, 500)]
    sfx_found = []
    sfx_run = []
    sfx_finish = [(1047, 500)]
    sfx_stop = [(1319, 250), (1319, 250)]

    def sfx(select):
        if allow_sfx:
            for frequency, duration in select:
                sound.beep(freq=frequency, duration=duration, volume=50)
                time.sleep_ms(duration)

    # 3.2.3 Sequencer
    async def sequencer(color_port, startup_chime = True):

        # Prerequisites
        nonlocal is_running
        is_ready = False
        active = None
        last_detected = None

        # Visual Indicators
        def idle():
            light.color(light.POWER, color.WHITE)
            light.color(light.CONNECT, color.RED)
            light_matrix.clear()

            inactive_icon = [
                (1, 1, 50), (1, 2, 50), (1, 3, 50),
                (2, 1, 50), (2, 3, 50),
                (3, 1, 50), (3, 2, 50), (3, 3, 50)
            ]

            for x, y, brightness in inactive_icon:
                light_matrix.set_pixel(x, y, brightness)

        idle()

        if startup_chime:
            sfx(sfx_hithere)

        # Active Sequencer Loop
        while True:

            detected = color_sensor.color(color_port)

            # Update status lights and matrix real time based on the color detected (attachment prescence)
            if detected in MISSION_MAP:

                # Exhibit found sound effect
                sfx(sfx_found)

                # Illuminate found colors
                light.color(light.POWER, color.GREEN)
                light.color(light.CONNECT, detected)

                # Readies the sequencer for execution
                is_ready = True
                active = MISSION_MAP[detected]['run_slot']

                # Allows the found sequencer number to show unconditionally
                if detected != last_detected: # Extract and write the specific run number string during state change
                    await light_matrix.write(MISSION_MAP[detected]['number'])
                    last_detected = detected

            else:

                # Show a not-found attitude (idle)
                idle()

                # Trace back to entry point
                is_ready = False
                last_detected = None
                active = None

            # Check for Right Button Press ONLY if an attachment is verified in the dictionary
            if (is_ready and
                active is not None and
                button.pressed(button.RIGHT)):

                # Exhibit run sound effect
                sfx(sfx_run)

                # Illuminate orange to indicate the run in progress
                light.color(light.POWER, color.ORANGE)

                # Entry point for cancel option
                is_running = True

                # Execute the specific function stored in active, disable cancel option after execution
                try:
                    await active()
                finally:
                    is_running = False

                # Finish sound effect
                sfx(sfx_finish)

                # Prevent button double-triggering
                await runloop.sleep_ms(500)

            await runloop.sleep_ms(100)
    
    # 3.2.4 Cancel Active Loop
    async def cancel():
        while True:

            # Press the left button when an active function is running to halt execution
            if is_running and button.pressed(button.LEFT):
                raise Abort()

            await runloop.sleep_ms(50)

    # 3.2.5 Running Entry Point
    first_boot = True

    while True:
        try: # Run the sequencer and the cancel coroutines
            runloop.run(sequencer(color_port_input, first_boot), cancel())
        except Abort: # If an abort is necessary

            # Passive (internal behavior)
            first_boot = False                    # Prevents additional startup chime
            is_running = False                    # The robot is no longer autonomous

            # Active (external behavior)
            abort_procedure()                     # Stops all moving motors
            sfx(sfx_stop)                         # Stop chime
            light.color(light.POWER, color.RED)   # Illuninate red to signal stoppage
            time.sleep_ms(100)
            
            while button.pressed(button.LEFT):    # Prevent double-triggering
                time.sleep_ms(50)
