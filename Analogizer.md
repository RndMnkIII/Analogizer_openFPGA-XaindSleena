# Analogizer: SNAC controllers in Xain'd Sleena

Every controller is translated to the standard Analogue Pocket controls (D-pad, A, B, X, Y,
L1, R1, L2, R2, SELECT, START); the drawings show which Pocket control each physical button
gives. SEGA pads and light guns are listed with the rest, with the core that reads them. The
label on each drawing is the position of the Analogizer **A/B switch** that controller needs.
What each Pocket control does in the game is in the [last section](#what-each-pocket-control-does-in-the-game).

## Choosing the controller

The controller type and the player assignment are read from `/Assets/analogizer/common/analogizer.bin`.
Create or change that file with either of these:

- **Analogizer Toolbox**, the Pocket core that does it without a computer (it also tests
  controllers and video modes).
- [**Analogizer Configurator**](https://github.com/RndMnkIII/AnalogizerConfigurator), the desktop
  application (release 0.8 or later for N64).

For two players choose the assignment `SNAC P1,P2 -> Pocket P1,P2`.
Unplug the controllers before changing the controller type.

## All controllers

| Controller | A/B switch | How to select it | Works in | Players |
| :--------- | :--------: | :--------------- | :------- | :-----: |
| DB15 arcade stick | **A** | 0x01 (0x09 fast) | Xain'd Sleena | 2 |
| NES pad | **A** | 0x02 | Xain'd Sleena | 2 |
| NES Zapper | **A** | NES adapter; `analogizer.bin` type NES (0x02); core menu `Use Zapper` > `SNAC Zapper` | [openfpga-NES-Analogizer](https://github.com/RndMnkIII/openfpga-NES-Analogizer) | — |
| SNES pad | **A** | 0x03 (0x0B swaps A,B<->X,Y) | Xain'd Sleena | 2 |
| Nintendo 64 | **A** | 0x15 | Xain'd Sleena | 2 |
| Master System pad | **B** | DB9 adapter; core menu `SEGA SNAC` > `SMS/Light Phaser SNAC` | [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS) | — |
| Mega Drive / Genesis, 3 and 6 buttons | **B** | DB9 adapter + Genesis harness; core menu `SEGA SNAC` > `Genesis SNAC` | [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS) | — |
| Light Phaser | **B** | DB9 adapter; core menu `SEGA SNAC` > `SMS/Light Phaser SNAC` | [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS) | — |
| PC Engine, 2 and 6 buttons | **A** | 0x04 / 0x05 | Xain'd Sleena | 1 |
| PC Engine multitap | **A** | 0x06 | Xain'd Sleena | 2 |
| PlayStation, digital (125 / 250 kHz) | **B** | 0x10 / 0x11 | Xain'd Sleena | 2 |
| PlayStation, analog (125 / 250 kHz) | **B** | 0x12 / 0x13 | Xain'd Sleena | 2 |
| G-Con 45 | **B** | PSX adapter + sync cable; core menu `Analogizer: Controllers` | [openfpga-PlayStation](https://github.com/GuardianSoul/openfpga-PlayStation/releases/tag/v0.6.2) 0.6.2 | — |
| PS/2 keyboard + NES or SNES pad | **A** | 0x0C / 0x0D | Xain'd Sleena | keyboard + 1 |
| PS/2 keyboard + 2 DB15 | **A** | 0x0E | Xain'd Sleena | keyboard + 2 |
| PS/2 keyboard only | **A** | 0x0F | Xain'd Sleena | keyboard |

Values such as 0x01 are the controller type in `analogizer.bin`.
Light guns need a CRT fed by the Analogizer at 15 kHz: they do not work on LCD screens or with the 31 kHz (scandoubler) output.

## Drawings

### DB15 (arcade stick)

<img src="doc/analogizer/pad_db15.svg" width="640" alt="DB15 arcade stick mapping">

Six-button sticks: E gives L1 and F gives R1.

### NES

<img src="doc/analogizer/pad_nes.svg" width="640" alt="NES pad mapping">

### NES Zapper

Not read by this core: it works in [openfpga-NES-Analogizer](https://github.com/RndMnkIII/openfpga-NES-Analogizer).

<img src="doc/analogizer/gun_zapper.svg" width="640" alt="NES Zapper controls">

Plug it into the second port of a two-port NES SNAC adapter, or into the only port of a
one-port adapter.

### SNES

<img src="doc/analogizer/pad_snes.svg" width="640" alt="SNES pad mapping">

With the type `SNES A,B<->X,Y` the face buttons are swapped in pairs: SNES X gives A, Y gives B,
A gives X and B gives Y.

### Nintendo 64

<img src="doc/analogizer/pad_n64.svg" width="640" alt="Nintendo 64 pad mapping">

Needs the N64 SNAC board and its cable harness, switch position **A**. The D-pad and the stick
both move; the C buttons give C-Left → X, C-Up → Y, C-Down → L2, C-Right → R2, and Z gives select (coin). These cores poll two pads. **Not tested yet with real controllers in this core.**

### Master System pad

Not read by this core: it works in [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS).

<img src="doc/analogizer/pad_sms.svg" width="640" alt="Master System pad mapping">

### Mega Drive / Genesis, 3 buttons

Not read by this core: it works in [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS).

<img src="doc/analogizer/pad_md3.svg" width="640" alt="Mega Drive 3-button pad mapping">

### Mega Drive / Genesis, 6 buttons

Not read by this core: it works in [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS).

<img src="doc/analogizer/pad_md6.svg" width="640" alt="Mega Drive 6-button pad mapping">

A Mega Drive pad can still be used in this core as a DB15 pad through a Genesis to Neo Geo
adapter (the DB15 adapter must supply 5 V on its power pin). Which button gives which depends
on that adapter: check it with the controller test of Analogizer Toolbox.

### Light Phaser

Not read by this core: it works in [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS).

<img src="doc/analogizer/gun_phaser.svg" width="640" alt="Light Phaser controls">

### PC Engine / TurboGrafx-16, 2 buttons

<img src="doc/analogizer/pad_pce2.svg" width="640" alt="PC Engine 2-button pad mapping">

The multitap uses this same two-button mapping.

### PC Engine, 6 buttons

<img src="doc/analogizer/pad_pce6.svg" width="640" alt="PC Engine 6-button pad mapping">

### PlayStation (DualShock / DualShock 2)

<img src="doc/analogizer/pad_psx.svg" width="640" alt="PlayStation pad mapping">

Switch position **B**. L3 and R3 give L3 and R3. In the analog types the directions come from the
left stick and the D-pad is not used; in the digital types they come from the D-pad.

### G-Con 45

Not read by this core: it works in [openfpga-PlayStation](https://github.com/GuardianSoul/openfpga-PlayStation/releases/tag/v0.6.2) 0.6.2.

<img src="doc/analogizer/gun_guncon.svg" width="640" alt="G-Con 45 controls">

The game reads the gun directly. It also needs the sync cable from the Pocket link port: the
core sends CSYNC on the SO pin while it detects the gun.

### PS/2 keyboard

<img src="doc/analogizer/keyboard_ps2.svg" width="640" alt="PS/2 keyboard keys">

B1 and B2 are button 1 and button 2 of each player. The keyboard cannot be used together with
N64 or PlayStation pads: it has its own controller types (0x0C to 0x0F).

## Analogizer 480i / 480p output (NTSC exact timing hack)

Menu option **Analogizer 480i/480p (NTSC 59.94Hz Hack): Off (Native 15kHz), 480i, 480p**. It is intended for
modern CRT TVs (16:9, HDTV, and above all **YPbPr** inputs) that reject the 15 kHz arcade timing or the
non-standard 16.32 kHz of the *60Hz (Standard)* option.

What it does when 480i or 480p is selected:

* The PLL is reconfigured to an **exact NTSC** clock: line rate 4.5 MHz / 286 = **15734.2657 Hz**, `clk_sys` 48.335664 MHz
  (fractional-N word `0x1D21B041`, error below 0.01 ppb).
* The core vertical counter is shortened (hack, `NTSC_TIMING` in `XSleenaCore_CLK`) to frames of **262 and 263 lines
  alternating** (VBLANK 22 / 23 lines): 525 lines every two frames, **59.94006 Hz**, with the same 240 visible lines.
  The game runs about **+4.3 % faster** (the frame rate is 59.94 Hz instead of 57.44 Hz), and the sound is about +0.7 %
  higher in pitch (same clock ratio as the line rate). The number of FIRQ per frame and the NMI are unchanged.
  For the faithful timing use *Video Timing: 57.44Hz (Native)* with the output option *Off*.
* A new output stage (`ntsc_480_out.sv`) generates its own **standard sync** from the core line grid (it does not copy the core sync):
  * **480i**: 525 lines, two interlaced fields, 6 equalizing + 6 serration + 6 equalizing pulses (SMPTE 170M / BT.470),
    hsync 4.7 us, equalizing 2.3 us. Both fields show the same 240 lines (240p inside 480i).
  * **480p**: every core line is output twice (31468.5 Hz), 6 line vertical sync, hsync 2.3 us (bi-level sync).
  * The 256 pixels fill the 4:3 picture area (**5 clk per pixel in 480p, 10 in 480i**, 26.5 us / 53 us, centered in the
    active area as in CEA-861) and the porches are black. The picture start is 36 half lines (480i) / 36 lines (480p)
    after the beginning of the vertical sync, as in the standard modes.
  * The OSD horizontal / vertical offsets (Pocket Start + D-pad inside the core OSD) move the picture (+-15 core pixels,
    +-15 core lines).
* Applies to the Analogizer video types **RGBS, RGsB and YPbPr**. The Y/C and scandoubler types keep their own timing
  (the exact NTSC clock also makes the Y/C color subcarrier coherent).
* If you pick a 480 mode the *Video Timing* option is ignored (the NTSC exact set is used).

Not tested on real hardware yet: please report the behaviour of your CRT / HDTV (the sync is generated to the standards,
but every TV has its own tolerances).

## What each Pocket control does in the game

| Pocket control | Xain'd Sleena |
| :------------- | :------------ |
| D-pad | Move |
| A | Button 1 |
| B | Button 2 |
| SELECT | Insert coin |
| START | Start |
| L1 | Player 2 START (continue) |
| R1 | Show / hide the Top 10 Ko-fi contributors |
| START + D-pad | Move the picture (opens the OSD) |

The game uses the player 1 controls for both players; the second pad is only needed for its own
START and coin.
