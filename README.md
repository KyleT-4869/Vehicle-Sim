# Vehicle simulation: starter kit

## Run it

You need Python 3.8 or newer. There is nothing to `pip install`. Some systems
need a one-time setup first: see the table below.

```
python controller.py
```

On some computers the command is `python3 controller.py`.

A window opens with an empty grid. Nothing is drawn yet, because the pieces
are not connected. After you edit a file, close the window and run the
command again.

If the window opens behind your terminal, or the keys do nothing, click the
window once.

If the program stops with a message instead of opening a window, the message
tells you what to install or change for your system. The usual cases:

| System | What to know |
| --- | --- |
| Windows | Use Python from python.org or the Microsoft Store, and run it from PowerShell or Command Prompt. |
| macOS | The Python that comes with macOS cannot draw the window. Use Python from python.org or Homebrew. |
| WSL | Needs `sudo apt install python3-tk` and a WSL that can show windows (Windows 11, or Windows 10 after `wsl --update`). Running with Python for Windows from PowerShell also works. |
| Linux | Needs your distribution's tkinter package, for example `sudo apt install python3-tk`. |

## Files

| File | What it is | Edit it? |
| --- | --- | --- |
| `controller.py` | Where your code goes. | Yes |
| `INTERFACE.md` | Describes what each piece offers. Read this first. | No |
| `display.py` | The Display piece: window, keyboard, mouse. | No |
| `vehicle.py` | The Vehicle piece: movement. | No |
| `autopilot.py` | The Autopilot piece: steering toward a destination. | No |

If you think one of the pieces needs a change to do what you want, do not
change it. Tell us what you would change, and why, in your notes.

## Your notes

Replace this section with your answers before you submit.

- I chose the boat and the submarine, and the reason is because SeeByte is a marine focused company.
- Assuming that the key in question is a movement key (up, down, left, right), the vehicle will abandon it's original clicked point and go to where the user directs it to instead.
- When the vehicle arrives at a clicked point, it enters the AT_REST state and cease all movement until given new command.
- I implemented two different ways to handle when a vehicle arrive at the edge of the world:
  1. The vehicle stops there and can't proceed pass that point.
  2.  The vehicle reappear on the opposite side just like in that game "Snake".
- Known problems: 
  1.  RETRACE_MOVEMENT speed is limited because of it's design.
  2.  If vehicle runs for too long, the features implemented for RETRACE_MOVEMENT will eventually take up a lot of memory.
  3.  KEY_MOVEMENT input handling leaves room for improvement.
  4.  Vehicle speed and momentum when out of bounds is not preserved.

- What I would do more next time: 
  1.  Come up with a better key board movement handling, similar to how one would drive a car.
  2.  Add in a "Log" class to document all of the vehicle's state and where's it has travelled.
  3.  The world dimension, its' WIDTH and HEIGHT are currently hard coded, come up with a way to make it dynamic.

- Resources used:
  1. ChatGPT: debugging and general questions
  2. GeeksforGeeks
  3. Python documentation