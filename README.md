###### Effective 2026.12.29 (Version #10 Latest)
## SolarisLib v.0.2 (alpha)


>[!IMPORTANT]
>Rough draft (not final)
>
>May become part of official TrcLib - FLL in the future

<br>
Started by a TRC veteran in Bellevue International School, SolarisLib brings reliable and streamlined integration of requisite FLL tools and plugins such as gyros, sequencing, and tuning to SPIKE 3 firmware.

- **More in the first, less in the second** - By investing heavily in core frameworks early on, Solaris enables teams to accelerate future development with zero extra effort.

- **Straight-forward install** - Deploy the library to your robot by simply running the mission in the app. Updated your code? Run it again to override your old code.

- **Customizability** - Solaris already provides awesome tools and enhancements such as the sequencer, but you can fork this repository to configure this framework specifically for you.

- **Lightweight** - Built using vanilla LEGO Micropython using no other external imports.
<br><br>

### How it works:
You download the `SolarisLib - Package.llsp3` file and run the code with your hub connected. This essentially puts everything into the flash memory of the SPIKE hub. Once done, the program will terminate itself from running and you can use the entire library. To start, declare an import from the library for the desired submodule. For instance:
```python
from solaris_lib import sequencer

sequencer.add_instance(R1, 1, color.RED)
```
OR
```python
from solaris_lib.sequencer import add_instance

add_instance(R2, 2, color.MAGENTA)
```
It may help to expand the import if you are interested in all submodules so you can make note of what each submodule does as such:
```python
from solaris_lib import(
    info,       # Displays important information when needed.
    movement,   # Provides gyro assistance and general helper movements.
    sequencer,  # Automate mission selection using color sensor.
    tools,      # Tune and use helping features.
)
```
For extra documentation, refer to the **SolarisLib Handbook** (which doesn't exist yet).
<br><br>

### File Structure:
```bash
__init__.py/
│
├─ info/      # Acts as a knowledge base for the library and its modules.
│    ├─ info.about()                                                 # Displays information about the library, legal, and statistics.
│    └─ info.glossary(command = None)                                # Explains all modules and their uses. Or, explain just one specific module. Leave parameters blank for all modules and input a module of choice in quotes.
│
├─ movement/  # Movement essentials and enhancements.
│    ├─ movement.pairing_movement(pair, left_motor, right_motor)     # Motor pairs for library essentials. Without calling, default is PAIR_1 with port.A and port.B.
│    ├─ movement.move(degrees, steering, velocity)                   # A wrapper function that returns the parameters inputted in `motor_pair.move_for_degrees()`. Awaitable.
│    ├─ movement.show_gyro_angle(select_tuple)                       # Choose to display the gyro angle in degrees between yaw (0), pitch (1), or roll (2) in a container in the app.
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
     └─ # coming soon!

```


### Setup: deploying the library
- Download and open the file `SolarisLib - Package.llsp3`.
- Connect to your hub.
- Make sure you run this on an obscure slot (such as slot `19`).
- Run the code.
<br><br>

### Application:
- There are `4` modules:
    - Info
    - Movement
    - Sequencer
    - Tools
<br><br>

### Want to wipe the framework? There are two ways:
1. #### Wipe the specific file
- Change the executing function from `executing function` to `wipe function`.
- Run the code.
<br><br>
2. #### Wipe everything (aka performing a factory reset)
- With SPIKE app - Connect your hub for this
    - Select the hub menu on the top left.
    - Click on the ellipses.
    - Then click on “Reset Settings”.

- Without SPIKE app - Make sure your robot is turned off and backup your code!
    - Hold down the hub’s power button until it is flashing purple (around 5 seconds).
    - Let the purple light flash 3 times, then let go for a very short time and hold down again.
    - Hold until you cycle on red (the cycle is turquoise, yellow, red). Take your time on this.
    - Once you land on red, let go of the power button.
<br>

### License:

The SolarisLib Handbook will document the License(s) involved.
The MIT will most likely govern the License when transferring to TrcLib is complete.
