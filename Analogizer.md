# Analogizer: SNAC controllers in Xain'd Sleena

Every controller is translated to the standard Analogue Pocket controls (D-pad, A, B, X, Y,
L1, R1, L2, R2, SELECT, START); the drawings show which Pocket control each physical button
gives. What each Pocket control does in the game is in the [last section](#what-each-pocket-control-does-in-the-game).

## Choosing the controller

The controller type and the player assignment are read from `/Assets/analogizer/common/analogizer.bin`.
Create or change that file with either of these:

- **Analogizer Toolbox**, the Pocket core that does it without a computer (it also tests
  controllers and video modes).
- [**Analogizer Configurator**](https://github.com/RndMnkIII/AnalogizerConfigurator), the desktop
  application (release 0.8 or later for N64).

For two players choose the assignment `SNAC P1,P2 -> Pocket P1,P2`.
Unplug the controllers before changing the controller type.

| Controller type | Value | A/B switch | Players in this core |
| :-------------- | :---: | :--------: | :------------------: |
| DB15 / DB15 Fast | 0x01 / 0x09 | A | 2 |
| NES | 0x02 | A | 2 |
| SNES / SNES with A,B<->X,Y | 0x03 / 0x0B | A | 2 |
| PC Engine 2-button / 6-button | 0x04 / 0x05 | A | 1 |
| PC Engine multitap | 0x06 | A | 2 |
| PS/2 keyboard + NES 1P / SNES 1P | 0x0C / 0x0D | A | keyboard + 1 pad |
| PS/2 keyboard + DB15 2P | 0x0E | A | keyboard + 2 pads |
| PS/2 keyboard only | 0x0F | A | keyboard |
| PSX digital (125 / 250 kHz) | 0x10 / 0x11 | B | 2 |
| PSX analog (125 / 250 kHz) | 0x12 / 0x13 | B | 2 |
| N64 | 0x15 | A | 2 |

## DB15 (arcade stick)

<img src="doc/analogizer/pad_db15.svg" width="640" alt="DB15 arcade stick mapping">

Six-button sticks: E gives L1 and F gives R1.

## NES

<img src="doc/analogizer/pad_nes.svg" width="640" alt="NES pad mapping">

## SNES

<img src="doc/analogizer/pad_snes.svg" width="640" alt="SNES pad mapping">

With the type `SNES A,B<->X,Y` the face buttons are swapped in pairs: SNES X gives A, Y gives B,
A gives X and B gives Y.

## PC Engine / TurboGrafx-16, 2 buttons

<img src="doc/analogizer/pad_pce2.svg" width="640" alt="PC Engine 2-button pad mapping">

The multitap uses this same two-button mapping.

## PC Engine, 6 buttons

<img src="doc/analogizer/pad_pce6.svg" width="640" alt="PC Engine 6-button pad mapping">

## PlayStation (DualShock / DualShock 2)

<img src="doc/analogizer/pad_psx.svg" width="640" alt="PlayStation pad mapping">

Switch position **B**. L3 and R3 give L3 and R3. In the analog types the directions come from the
left stick and the D-pad is not used; in the digital types they come from the D-pad.

## Nintendo 64

<img src="doc/analogizer/pad_n64.svg" width="640" alt="Nintendo 64 pad mapping">

Needs the N64 SNAC board and its cable harness, switch position **A**. The D-pad and the stick
both move. These cores poll two pads. **Not tested yet with real controllers in this core.**

## PS/2 keyboard

<img src="doc/analogizer/keyboard_ps2.svg" width="640" alt="PS/2 keyboard keys">

B1 and B2 are button 1 and button 2 of each player. The keyboard cannot be used together with
N64 or PlayStation pads: it has its own controller types (0x0C to 0x0F).

## SEGA pads and light guns (in other cores)

This core does not read these natively. They work in the cores below, and the drawings show
the Pocket control each button gives **in that core**.

| Controller | Core | SNAC adapter | A/B switch | How to enable it |
| :--------- | :--- | :----------- | :--------: | :--------------- |
| Master System pad | [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS) (SMS, Game Gear, SG-1000) | DB9 | B | Core menu `SEGA SNAC` > `SMS/Light Phaser SNAC` |
| Mega Drive 3 and 6-button pads | [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS) | DB9 + Genesis harness | B | Core menu `SEGA SNAC` > `Genesis SNAC` |
| Light Phaser | [openfpga-SMS](https://github.com/RndMnkIII/openfpga-SMS) | DB9 | B | Core menu `SEGA SNAC` > `SMS/Light Phaser SNAC` |
| NES Zapper | [openfpga-NES-Analogizer](https://github.com/RndMnkIII/openfpga-NES-Analogizer) | NES | A | `analogizer.bin`: NES, `SNAC P1,P2 -> Pocket P1,P2`. Core menu `Use Zapper` > `SNAC Zapper` |
| G-Con 45 | [openfpga-PlayStation](https://github.com/GuardianSoul/openfpga-PlayStation/releases/tag/v0.6.2) 0.6.2 | PSX + sync cable | B | Core menu `Analogizer: Controllers` |

A Mega Drive pad can still be used in this core as a DB15 pad through a Genesis to Neo Geo
adapter (the DB15 adapter must supply 5 V on its power pin). Which button gives which depends
on that adapter: check it with the controller test of Analogizer Toolbox.

### Master System pad

<img src="doc/analogizer/pad_sms.svg" width="640" alt="Master System pad mapping">

### Mega Drive / Genesis, 3 buttons

<img src="doc/analogizer/pad_md3.svg" width="640" alt="Mega Drive 3-button pad mapping">

### Mega Drive / Genesis, 6 buttons

<img src="doc/analogizer/pad_md6.svg" width="640" alt="Mega Drive 6-button pad mapping">

### Light Phaser

<img src="doc/analogizer/gun_phaser.svg" width="640" alt="Light Phaser controls">

### NES Zapper

<img src="doc/analogizer/gun_zapper.svg" width="640" alt="NES Zapper controls">

Plug it into the second port of a two-port NES SNAC adapter, or into the only port of a
one-port adapter.

### G-Con 45

<img src="doc/analogizer/gun_guncon.svg" width="640" alt="G-Con 45 controls">

The game reads the gun directly. It also needs the sync cable from the Pocket link port: the
core sends CSYNC on the SO pin while it detects the gun.

Light guns need a CRT fed by the Analogizer at 15 kHz: they do not work on LCD screens or with the 31 kHz (scandoubler) output.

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

