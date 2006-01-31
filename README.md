# VBA Express

- Author:  Asher256
- Website: https://www.asher256.com/projects/vbaexpress/

## Introduction
VBA Express is a frontend for VisualBoyAdvance, designed to provide a simple and user-friendly interface for managing and launching your Game Boy Advance games.

With VBA Express, you can:
* Configure graphics, sound, controls, paths, and other emulator settings
* Launch your games quickly by pressing the **"Play!"** button

This version has been tested with VisualBoyAdvance versions 1.7.1 and 1.7.2.

## How to Install the Emulator (VisualBoyAdvance)
VBA Express is only a frontend application and therefore requires the VisualBoyAdvance emulator to function.

## Installing the Emulator
VBA Express requires the VisualBoyAdvance emulator to run your Game Boy Advance games. You can download the emulator from:

http://vba.ngemu.com

IMPORTANT: VBA Express will attempt to locate the `VisualBoyAdvance` executable automatically by searching the directories listed in the `$PATH` environment variable.

## How to Install VBA Express (the Frontend)
You can install the `vbaexpress` executable by copying it to `/usr/local/bin` (or any other directory included in the `$PATH` environment variable).

## How to Compile the Source
Before compiling VBA Express, install the following dependencies:

- FLTK: www.fltk.org
- FLU:  www.osc.edu/~jbryan/FLU
- SDL:  www.libsdl.org

Once the dependencies are installed, you can compile and install VBA Express using the following command:

```bash
make && sudo make install

```
