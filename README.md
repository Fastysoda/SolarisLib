###### Effective 2027.01.01 (Version #34 Latest)
## SolarisLib v.0.5 (beta)


>[!IMPORTANT]
>May become part of official TrcLib - FLL in the future

<br>
Started by a TRC veteran in Bellevue International School, SolarisLib brings reliable and streamlined integration of requisite FLL tools and plugins such as gyros, movement, and tuning to SPIKE 3 firmware, including the Color Sensor Mission Sequencer, the Swiss Army knife of FLL.

### Why should you choose SolarisLib?

- **More in the first, less in the second** - By investing heavily in core frameworks early on, Solaris enables teams to accelerate future development with zero extra effort.

- **Straight-forward install** - Deploy the library to your robot by simply running the mission in the app and following the directions on the console. Updated your code? Run it again to override your old code.

- **Customizability** - Solaris already provides awesome and intuitive tools and enhancements, but you can fork this repository to configure this framework specifically for you.

- **Lightweight** - Built using vanilla LEGO Micropython using no other external imports.
<br><br>

### How to setup:
You download the `SolarisLib - Package.llsp3` file and run the code with your hub connected on an obscure slot such as slot `19`.

When you run the code, a small animation plays on the hub, and on the console, a setup wizard shows the written instructions:
```
Welcome to the SolarisLib installer wizard.
On your hub, hold the button corresponding to your decision. Hold until you hear a short beep:

Install SolarisLib (R) - Erase SolarisLib (L)
```
To install the library, hold the right-side hub button until you hear a beep. Once the installation process finishes, the program will automatically terminate itself from running, and you can use the library. This essentially puts everything into the flash memory of the SPIKE hub.

To use the library on your desired file, declare an import on the top of your program.
If you prefer to import the entire submodule:
```python
from solaris_lib import sequencer

# Declare functions as methods through the parent submodule:
sequencer.add_instance(R1, 1, color.RED)
```
OR import necessary functions from a submodule:
```python
from solaris_lib.sequencer import add_instance

# Only call the function from the parent submodule directly:
add_instance(R2, 2, color.MAGENTA)
```
Below is a list of all SolarisLib submodules and their general uses in brief:
```python
from solaris_lib import(
    info,       # Displays important information about the library when needed.
    movement,   # Provides gyro assistance and general helper movements.
    sequencer,  # Automate mission selection using color sensor and dictionary.
    tools,      # Tune and use helping features.
)
```
When importing SolarisLib to your file, ignore the syntax error underline. The library works, but the IDE doesn't recognize it.

If you no longer wish to keep SolarisLib on your hub but want to retain all your hub program slots, you can run the installer and hold the left-side hub button instead. Or you can **perform a factory reset on the hub**, which will wipe your files. If you choose the first option, any files that use SolarisLib will become unusable until you reinstall the library.

- For all functions and their uses, refer to the section [File Structure](#file-structure) below (or click the link).
- For an example of how the library is used, refer to the file `SolarisLib - Root.llsp3`.
- For extra documentation, refer to the **SolarisLib Handbook** (which doesn't exist yet).
<br><br>

### File Structure:
```bash
__init__.py/
│
├─ about()                                                 # Displays information about the library, legal, and statistics.
├─ glossary(command = None)                                # Explains all modules and their uses. Or, explain just one specific module. Leave parameters blank for all modules and input a module of choice in quotes.
│
├─ movement/  # Movement essentials and enhancements.
│    ├─ movement.pairing_movement(pair, left_motor, right_motor)     # Motor pairs for library essentials. Without calling, default is PAIR_1 with port.A and port.B.
│    ├─ movement.move(deg, ste, vel, accel=750, decel=750)           # A wrapper function that returns the parameters inputted in `motor_pair.move_for_degrees()` as degrees, steering, and velocity as required arguments while acceleration and deceleration are optional. Awaitable.
│    ├─ movement.gyro_turn(turning, steering, velocity)              # Uses gyro to turn to a constant angle at various steering modes.
│    ├─ movement.gyro_forward(distance, velocity)                    # Uses gyro with k-proportional gains to self-correct angular errors during linear movement going for a relative distance in degrees.
│    ├─ movement.set_lqr_controller(k_pos, k_vel, min_speed)         # (HEAVY DEVELOPMENT) Sets LQR gains for LQR related gyro movement.
│    └─ movement.lqr_turn(turn, max_speed)                           # (HEAVY DEVELOPMENT) Uses gyro with an LQR algorithm to turn the robot providing acceleration and overshoot correction. Basically a better version of the simple gyro turn. Good for math nerds.
│
├─ sequencer/ # The Swiss Army knife of FLL and our signature catalyst. Uses a color sensor to identify and execute missions quickly from a mission dictionary. 
│    ├─ sequencer.add_instance(function, slot, color[constant])      # Adds the specified function to the dictionary, assigning it a number to display and a color constant for the sequencer to detect.
│    ├─ sequencer.settings(setting, value)                           # Modifies a characteristic that changes the sequencer interface and/or experience.
│    └─ sequencer.run(color_port)                                    # The runtime for the sequencer. Takes a port to use as the receiving color sensor.
│
└─ tools/     # Miscellaneous functions.
     └─ tools.show_gyro_angle(select_tuple)                          # Choose to display the gyro angle in degrees between yaw (0), pitch (1), or roll (2) in a container in the app.

```

### License:

The SolarisLib Handbook will document the License(s) involved.

The MIT will most likely govern the License when transferring to TrcLib is complete.
