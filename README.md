###### Effective 2026.12.9 (Version #0.1 Latest)
## HorizonLib/SolarisLib (Block) v.0.0.2 (pre-alpha)


>[!IMPORTANT]
>Rough draft (not final)
>
>May become part of official TrcLib - FLL in the future

<br>

- Written language is the Block Code Format
- Contains the following submodules:
    - Helper and Wrapper functions
    - Gyro Turning and Correction
    - Dictionary/sequencer
>[!Tip]
>HorizonLib is designed to be tuned to your liking. Gyroscope implentation is very limited and is in early access.

>[!Caution]
>The code in this project is not interchangeable with SolarisLib's Python variant (the original branch). Open a problem and specify which version of SolarisLib you are using should anything arise.

>[!Warning]
>It is inadvisable to follow SolarisLib's instructions and directly port it from Python to Block as there are certain things that are available in Python but are not available in Block code. When contributing, contribute to the correct branches.

Started by another TRC veteran at Bellevue International School, HorizonLib and SolarisLib bring reliable and streamlined integration of requisite FLL tools and plugins such as gyros, sequencing, and tuning to SPIKE 3 firmware in a simpler format

- **More in the first, less in the second** - By investing heavily in core frameworks early on, Solaris enables teams to accelerate future development with zero extra effort.

- **Straight-forward install** - Deploy the library to your robot by simply running the mission in the app. Updated your code? Run it again to override your old code.

- **Customizability** - Horizon provides custom blocks alongside pre-existing blocks.

- **Lightweight** - Built using vanilla LEGO Block Code and can be used in other programs
<br><br>

### How it works:
Using the custom blocks feature in Block Code, many of HorizonLib's blocks are designed for simplicity and swiftness.

### Setup: deploying the library
- Download and open the file `HorizonLib Factory Settings.llsp3` (specify name).
- Connect to your hub.
- Make sure you run this on an obscure slot (such as slot `20`).
- Run the code.
<br><br>

### Application:
- There are `4` modules:
    - Gyro
    - Sequencer
    - Tools
    - Help
<br><br>

### Want to wipe the framework? There are two ways:
1. #### Wipe the custom blocks
- Cut wherever the custom blocks are being used
- Cut the custom block definitions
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
