###### Effective 2026.11.02 (Version #2 Latest)
## SolarisLib v.0.1 (alpha)


>[!NOTE]
>Rough draft (not final)
>
>May become part of official TrcLib - FLL in the future

<br>

- Written language is in Python
- Contains the following submodules:
    - Gyro
    - PID (planned for the future)
    - Color sensor
    - Dictionary/sequencer

Started by a TRC veteran in Bellevue International School, SolarisLib brings reliable and streamlined integration of requisite FLL tools and plugins such as gyros, sequencing, and tuning to SPIKE 3 firmware.

- **More in the first, less in the second** - By investing heavily in core frameworks early on, Solaris enables teams to accelerate future development with zero extra effort.

- **Straight-forward install** - Deploy the library to your robot by simply running the mission in the app. Updated your code? Run it again to override your old code.

- **Customizability** - Solaris already provides error correction submodules and other improvements such as helper functions, but you can fork this repository to configure this framework specifically for your team.

- **Lightweight** - Built using vanilla LEGO Micropython using no other external imports.
<br><br>

### How it works:
Placeholder
<br><br>

### Setup: deploying the library
- Download and open the file `SolarisLib - Package.llsp3` (specify name).
- Connect to your hub.
- Make sure you run this on an obscure slot (such as slot `19`).
- Run the code.
<br><br>

### Application:
- There are `???` submodules:
    - Gyro
    - Sequencer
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

The SolarisLib Handbook will document the License. The MIT, GNU, and other Licenses may supplement.
