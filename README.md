# Xain'd Sleena Pocket OpenFPGA Core by RndMnkIII:
* [0.1.0 22/05/2026] Initial release with support for Analogizer adapte.
* [0.1.3 28/06/2025] Fixed Y/C and YPbPr video outputs. Fixed disable Pocket screen Analogizer option. Improved SDRAM controller stability.
* [0.1.5 27/07/2025] Fixed VBlank core signal. No trash data on the first line of Pocket screen.
* [0.1.6 28/07/25] Fixed video.json width
* [0.1.7 05/09/26] Added 68705-P5 MCU support using José Tejada @topapate [jt6805](https://github.com/jotego/jtcores/tree/master/modules/jt680x) core.
                   Added PS/2 keyboard support for P1/P2 players following MAME conventions. You can mix also with NES/SNES/DB15 game controls.
                   Fixed coin behaviour, now when a coin key press is detected a coin pulse of configurable duration is used instead.
* [0.1.8 06/09/26] Fixed VBLANK generation in Cocktail cabinet mode for Player 2.
* [0.2.1 20/12/26] For YPbPr (component video) CRT TV users, improve a lot the compatibility allowing to output compliant NTSC 480i/480p YpbPr video for TV.

![Xaind Sleena](/doc/PORTADA.jpg)

Pocket port of original Xain'd Sleena MiSTer FPGA core that I created in 2022. This release includes native
support for Analogizer adapter. Refer to the Analogizer wiki for instructions about Analogizer configuration.

## ☕ Support me

If you like this project, you can support me here:

- [![Patreon](https://img.shields.io/badge/Patreon-donate-orange)](https://patreon.com/RndMnkIII)
- [![PayPal](https://img.shields.io/badge/PayPal-donate-blue)](https://paypal.me/analogizer)

## Introduction
Xain'd Sleena (ザインドスリーナ) is a two genre Platformer and side-scrolling arcade video game produced by Technos in 1986. It was licensed for release outside of Japan by Taito. In the USA, the game was published by Memetron, and the game was renamed to Solar Warrior. The European home computer ports renamed the game to Soldier of Light.

## Gameplay
![Instructions](/doc/xain_sleena_preview.JPG)
The main character, Xain, is a galactic bounty-hunter who must defeat evil forces who oppress five different planets. The player can select any order to play the various planets, so, there is no 'official' sequence of play (For the U.S. version, this game was released as 'Solar Warrior'. This version goes through a set sequence instead of having to choose planets).

Each planet is played with right horizontal and vertical scrolling, shooting enemies and dodging natural hazards. Xain can crouch, double crouch (prone), jump and double jump. In some of the planets the player will need to kill a sub-boss to resume. Certain enemies carry a powerup which changes the default laser gun into a different weapon. The different weapons which are cycled through powerups include a laser-grenade gun, a 2-way gun, a spreadfire gun and a strong bullet gun with their own respective damage and directional firing capabilities.

At the end of the planet, the player goes into battle with a boss. Once defeated, the player plants a bomb into the boss' base and has ten seconds to escape in a starship.

The next half of the planet stage is an interlude stage during which the player must battle through waves of enemy ships while heading to the next planet. After three planets there is a battle through an asteroid field and against a giant mothership.

When all five planets are liberated, the player will play the longer final stage on a gigantic metallic fortress, facing the bosses previously met on each of the five planets. Fighting bosses in this stage is optional. Halfway through the stage the player plants a bomb on the fortress core and has 60 seconds to reach the exit hangar and jump into the starship.

sources: https://en.wikipedia.org/wiki/Xain%27d_Sleena


This Analogizer core uses a configuration file to select Analogizer adapter remaining options, not based on the Pocket's menu system. It is necessary to run an external utility [Pupdate >= 4.4.0](https://github.com/mattpannella/pupdate/releases)  or [AnalogizerConfigurator >= 0.4](https://github.com/RndMnkIII/AnalogizerConfigurator/releases) to generate such a file. Once generated, you must copy the `analogizer.bin` file to the `/Assets/analogizer/common` folder on the Pocket SD card. If this folder does not exist, you must create it. Check the refered utility for the relevant options for the Analogizer adapter: SNAC controller, SNAC controller assigments (how to map physical SNAC game controllers to the Pocket openFPGA framework PAD format), Video output and Blank the Pocket Screen (On/Off).

This utility allows you to do a few things beyond the usual SNAC controller type and assignment, or video output type and blank of the Pocket screen.

### Game Controls:
This game uses Player1 controls for both P1 and P2 players. The only exception is the continue button that is Player2 Start. For ease of use I've
mapped to Player2 Start to Player1 L1 button. Can be used also Player2 Start button if you have two game controllers connected.
The R1 button shows/hides the Top 10 Ko-fi contributors (this comes from the original MiSTer development that was sponsored using Ko-fi sponsorship).

### OSD Controls:
The current release allows to adjust Horizontal/Vertical offset of the image with a range of -15/+15 units using the combination of inputs Start + Up/Down/Left/Right
and change video mode using Start + Button A press. While the OSD is show the game is paused.

* ▶Start + ⬆️: increase Vertical Offset
* ▶Start + ⬇️: decrease Vertical Offset
* ▶Start + ⬅️: increase Horizontal Offset
* ▶Start + ➡️: decrease Horizontal Offset

The OSD also shows the Analogizer settings.

The core can output RGBS, RGsB, YPbPr, Y/C and SVGA scandoubler (50% scanlines) video signals.
| Video output | Status | SOG Switch(Only R2,R3 Analogizer) |
| :----------- | :----: | :-------------------------------: |     
| RGBS         |  ✅    |     Off                           |
| RGsB         |  ✅    |     On                            |
| YPbPr        |  ✅🔹  |     On                            |
| Y/C NTSC     |  ✅    |     Off                           |
| Y/C PAL      |  ✅    |     Off                           |
| Scandoubler  |  ✅    |     Off                           |

🔹 Tested with Sony PVM-9044D

| :SNAC game controller:                           | Analogizer A/B config Switch | Status |
| :----------------------------------------------- | :--------------------------- | :----: |
|  DB15                                            | A                            |  ✅    |
|  NES                                             | A                            |  ✅    |
|  SNES                                            | A                            |  ✅    |
|  PCENGINE                                        | A                            |  ✅    |
|  PCE MULTITAP                                    | A                            |  ✅    |
|  PSX DS/DS2 Digital DPAD                         | B                            |  ✅    |
|  PSX DS/DS2 Analog  DPAD                         | B                            |  ✅    |
|  PSX DS/DS2 Analog  DPAD                         | B                            |  ✅    |
|  N64                                             | A                            |  🧪    |
| *PS/2 Keyboard & Mouse + NES One Player          | A                            |  ✅    |
| *PS/2 Keyboard & Mouse + SNES One Player         | A                            |  ✅    |
| *PS/2 Keyboard & Mouse + DB15 Two Players        | A                            |  ✅    |
|  PS/2 Keyboard & Mouse + No SNAC game controller | A                            |  ✅    |

*With these modes you can used at the same time the keyboard and the enabled SNAC game controller.

N64 needs the N64 SNAC board (two pads in this core) and has not been tested yet with real controllers.
Controller drawings and button mapping: [Analogizer.md](Analogizer.md).

The controller type and the video output are set with **Analogizer Toolbox** (Pocket core) or with
[**Analogizer Configurator**](https://github.com/RndMnkIII/AnalogizerConfigurator) (desktop, release 0.8 or later for N64).

For PS/2 Keyboard the following keys are used:

| :Game Control:    | Key         |
| :---------------- | :---------- |
| Player1  Up       | Up Arrow    |   
| Player1  Down     | Down Arrow  |
| Player1  Left     | Left Arrow  |
| Player1  Right    | Right Arrow |
| Player1  Button 1 | L-Ctrl      |
| Player1  Button 2 | L-Alt       |
| Player2  Up       | R           |
| Player2  Down     | F           |
| Player2  Left     | D           |
| Player2  Right    | G           |
| Player2  Button 1 | A           |
| Player2  Button 2 | S           |
| Coin1             | 5           |
| Coin2             | 6           |
| Start1            | 1           |
| Start2            | 2           |
| Pause             | P           |

When Enabled in Pupdate, Analogizer Configurator or Analogizer Toolbox (use latest versions).

The Analogizer interface allow to mix game inputs from compatible SNAC gamepads supported by Analogizer (DB15 Neogeo, NES, SNES, PCEngine, PSX, N64) with Analogue Pocket built-in controls or from Dock USB or wireless supported controllers (Analogue support).

All Analogizer adapter versions (v1, v2 and v3) has a side slide switch labeled as 'A B' that must be configured based on the used SNAC game controller.
For example for use it with PSX Dual Shock or Dual Shock 2 native gamepad you must position the switch lever on the B side position. For the remaining
game controllers you must switch the lever on the A side position. 
Be careful when handling this switch. Use something with a thin, flat tip such as a precision screwdriver with a 2.0mm flat blade for example. Place the tip on the switch lever and press gently until it slides into the desired position:

```
     ---
   B|O  |A  A/B switch on position B
     ---   
     ---
   B|  O|A  A/B switch on position A
     ---
``` 

* **Analogizer** is responsible for generating the correct encoded Y/C signals from RGB and outputs to R,G pins of VGA port. Also redirects the CSync to VGA HSync pin.
The required external Y/C adapter that connects to VGA port is responsible for output Svideo o composite video signal using his internal electronics. Oficially
only the Mike Simone Y/C adapters (active) designs will be supported by Analogizer and will be the ones to use.
However, depending on the type of screen you have, passive Y/C adapters could work with different degrees of success.

Support native PCEngine/TurboGrafx-16 2btn, 6 btn gamepads and 5 player multitap using SNAC adapter
and PC Engine cable harness (specific for Analogizer). Many thanks to [Mike Simone](https://github.com/MikeS11/MiSTerFPGA_YC_Encoder) for his great Y/C Encoder project.

You will need to connect an active VGA to Y/C adapter to the VGA port (the 5V power is provided by VGA pin 9). I'll recomend one of these (active):
* [MiSTerAddons - Active Y/C Adapter](https://misteraddons.com/collections/parts/products/yc-active-encoder-board/)
* [MikeS11 Active VGA to Composite / S-Video](https://ultimatemister.com/product/mikes11-active-composite-svideo/)
* [Active VGA->Composite/S-Video adapter](https://antoniovillena.com/product/mikes1-vga-composite-adapter/)

Using another type of Y/C adapter not tested to be used with Analogizer will not receive official support.

## Relevant Pocket menu options: 
* __Enable Analogizer: Off, On__: if you don't enable this option all functionality related to Analogizer will be disabled.
* __Video Settings > Video Timing: 57.44Hz (Native), 60.0Hz (Standard)__: alternates between the default native video mode (intended for CRT displays) or a more convenient 60Hz mode (intended for modern displays that don't play well with odd video timings)
* __Analogizer 480i/480p (NTSC 59.94Hz Hack): Off (Native 15kHz), 480i, 480p__: switches the PLL to the exact NTSC clock (15734.27 Hz line rate, 59.94 Hz frame rate, game speed +4.3%) and outputs standard 480i or 480p sync with a centered picture through the Analogizer (RGBS / RGsB / YPbPr), for modern CRT / HDTV TVs. See [Analogizer.md](Analogizer.md).
* __HACKS > CPU Turbo: 1.0x, 2.0x__: This tweak allows you to double the speed of the primary and secondary CPU, which results in more fluid movement in general but has some side effects, although it allows you to play the game until the end. Turn it on or off as you like during the game.

## Build and release (GitHub Actions)
The workflow `.github/workflows/build.yml` compiles the bitstream with Quartus Prime Lite 21.1 (Docker image `raetro/quartus:21.1`, the same one used by other openFPGA cores), converts it to `xain.rbf_r` (`tools/reverse_bits.py`) and packages the core as `RndMnkIII.XaindSleena_<version>_<date>.zip` (folders `Assets`, `Cores`, `Platforms`, `Presets`, ready to unzip in the root of the Pocket SD card).

* Every push builds the core and uploads the package (and the bitstream, fit/timing reports and log) as workflow artifacts. It can also be launched by hand from the *Actions* tab (*Run workflow*).
* A **release** is created when a tag `vX.Y.Z` is pushed. The tag must match the `version` of `dist/Cores/RndMnkIII.XaindSleena/core.json`, otherwise the workflow fails.

To make a new release:
```
python3 tools/bump_version.py patch      # or minor / major / X.Y.Z : updates version and date_release in core.json
git commit -am "Release X.Y.Z" && git push
git tag vX.Y.Z && git push origin vX.Y.Z
```

## ROM files:
You are not allowed to distribute and/or copy any rom contents related to this game using the core distribution files. You must be a legit propietary
of the hardware to use the ROM contents with this recreation. Use MRAtool (check tools/mra-tool folder and the associated .mra files) to create the required rom files and place inside of `/Assets/xainsleena/common` folder:

| :Name:                            | ROM Name      |
| :-------------------------------- | :------------ |
| Xaind Sleena (World)              | xsleena.rom   |
| Xain'd Sleena (Japan)             | xsleenaj.rom  |
| Solar-Warrior (US)                | solrwarr.rom  |
| Xain'd Sleena (bootleg, set 1)    | xsleenab.rom  |
| Xain'd Sleena (bootleg, bugfixed) | xsleenaba.rom |
| Xain'd Sleena (bootleg, set 2)    | xsleenabb.rom |

## Acknowledgments
* __José Tejada__ (__@topapate__) for his [jt6805](https://github.com/jotego/jtcores/tree/master/modules/jt680x) and [jt12](https://github.com/jotego/jt12) core and some advice about use it.
* __Martin Donlon__ (__@Wickerwaka__) for helping with the SDRAM controller and PLL reconfig, based on its fabulous Irem-M72 core (https://github.com/MiSTer-devel/Arcade-IremM72_MiSTer).
* __marcusJordan__ for Pocket interface files from OpenGateWare project.

* To all Ko-fi contributors for supporting this project:
__LovePastrami__, __Zorro__, __Juan RA__, __Deu__, __@bdlou__, __Peter Bray__, __Nat__, __Funkycochise__, __David__, __Kevin Coleman__, __Denymetanol__, __Schermobianco__, __TontonKaloun__, __Wark91__, __Dan__, __Beaps__, __Todd Gill__, __John Stringer__, __Moi__, __Olivier Krumm__, __Raymond Bielun__, __peerlow__, __ManuelDopazoAtalaya__, __ALU_Card__.

* To all the people who with their comments have encouraged me to continue with this project.
