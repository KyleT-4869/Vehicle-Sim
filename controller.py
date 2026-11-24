"""
controller.py - YOUR CODE GOES HERE.

You have been given three finished pieces:

    Display    opens the window, draws things, reports the keyboard and mouse
    Vehicle    knows how to move when it is given controls
    Autopilot  works out the controls that drive toward a destination

None of them knows the others exist. Right now they are created below but
not connected, so the window is empty and nothing happens.

Your job is to connect them so that the user can drive the vehicle:
  1. by clicking a point in the world, and
  2. by holding the arrow keys or WASD.

Read INTERFACE.md first. It describes what each piece offers.
You may add variables, functions, classes, and extra files as you see fit.

Run this file to start the simulation:  python controller.py
"""

from autopilot import Autopilot
from display import Display
from vehicle import Vehicle
from collections import deque

# Pick one: 'car', 'boat', 'drone', or 'submarine'.
VEHICLE_TYPE = "car"
x_units = 10
y_units = 10
queue = deque()

clicked_movement = False

display = Display(VEHICLE_TYPE)
vehicle = Vehicle(VEHICLE_TYPE)
autopilot = Autopilot()

def handle_click(x, y):
    global clicked_movement

    if display.keys.is_down("q"):
        modify_units_movement("+")

    elif display.keys.is_down("e"):
        modify_units_movement("-")

    elif display.keys.is_down("r"):
        modify_units_movement("r")
    
    else:
        clicked_movement = True
        display.show_marker(x, y)
        autopilot.set_destination(x, y)

def calculate_control_and_throttle():
    throttle, steering = autopilot.compute_controls(vehicle.x, vehicle.y, vehicle.heading, vehicle.speed)
    vehicle.set_controls(throttle, steering)

def modify_units_movement(signal):
    global x_units
    global y_units

    if x_units == 520 or y_units == 520:
        return
    
    if signal == "+":
        x_units += 10
        y_units += 10
    
    elif signal == "-":
        x_units -= 10
        y_units -= 10

    elif signal == "r":
        x_units = 10
        y_units = 10

    
def on_frame(dt):
    """Called about 60 times per second. dt is the seconds since the last call."""
    global clicked_movement
    report = ""

    if clicked_movement and autopilot.has_destination() and not display.keys.up and not display.keys.down and not display.keys.right and not display.keys.left:
        calculate_control_and_throttle()
        x, y = autopilot.destination
        report += f"{VEHICLE_TYPE} is travelling to {x:.0f}, {y:.0f}\n"

    elif display.keys.up or display.keys.down or display.keys.left or display.keys.right:
        clicked_movement = False
        if display.keys.up:
            autopilot.set_destination(vehicle.x, vehicle.y - y_units)

            if display.keys.down:
                autopilot.set_destination(vehicle.x, vehicle.y + y_units)

            if display.keys.right:
                autopilot.set_destination(vehicle.x + x_units, vehicle.y - y_units)

            if display.keys.left:
                autopilot.set_destination(vehicle.x - x_units, vehicle.y - y_units)
            
            calculate_control_and_throttle()

        if display.keys.right:
            autopilot.set_destination(vehicle.x + x_units, vehicle.y)

            if display.keys.up:
                autopilot.set_destination(vehicle.x + x_units, vehicle.y - y_units)

            if display.keys.down:
                autopilot.set_destination(vehicle.x + x_units, vehicle.y + y_units)

            if display.keys.left:
                autopilot.set_destination(vehicle.x - x_units, vehicle.y)
            
            calculate_control_and_throttle()

        if display.keys.left:
            autopilot.set_destination(vehicle.x - x_units, vehicle.y)

            if display.keys.up:
                autopilot.set_destination(vehicle.x - x_units, vehicle.y - y_units)

            if display.keys.down:
                autopilot.set_destination(vehicle.x - x_units, vehicle.y + y_units)

            if display.keys.right:
                autopilot.set_destination(vehicle.x + x_units, vehicle.y)

            calculate_control_and_throttle()

        if display.keys.down:
            autopilot.set_destination(vehicle.x, vehicle.y + y_units)

            if display.keys.up:
                autopilot.set_destination(vehicle.x, vehicle.y - y_units)

            if display.keys.right:
                autopilot.set_destination(vehicle.x + x_units, vehicle.y + y_units)

            if display.keys.left:
                autopilot.set_destination(vehicle.x - x_units, vehicle.y + y_units)

            calculate_control_and_throttle()

    display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)    
    vehicle.step(dt)

    report += f"{VEHICLE_TYPE} is travelling at {vehicle.speed:.0f} speed\n"
    report += f"{VEHICLE_TYPE} moving by {x_units:.0f} x units, and {y_units:.0f} y units"

    if vehicle.x > 900:
        vehicle.place(0, vehicle.y)
        display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

    if vehicle.x < 0:
        vehicle.place(900, vehicle.y)
        display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

    if vehicle.y > 600:
        vehicle.place(vehicle.x, 0)
        display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

    if vehicle.y < 0:
        vehicle.place(vehicle.x, 600)
        display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

    display.set_status(report)

    if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y) :
        autopilot.clear_destination()
        vehicle.stop()
        display.hide_marker()
        clicked_movement = False

display.draw_vehicle(450, 300, 0)
display.on_click(handle_click)
display.run(on_frame)
