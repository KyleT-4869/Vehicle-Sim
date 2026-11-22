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

# Pick one: 'car', 'boat', 'drone', or 'submarine'.
VEHICLE_TYPE = "car"
x_speed_modifier = 10
y_speed_modifier = 10
clicked_location = False

display = Display(VEHICLE_TYPE)
vehicle = Vehicle(VEHICLE_TYPE)
autopilot = Autopilot()

def handle_click(x, y):
    if display.keys.is_down("q"):
        modify_speed("+")

    elif display.keys.is_down("e"):
        modify_speed("-")

    elif display.keys.is_down("r"):
        modify_speed("r")
    
    else:
        display.set_status('you clicked %d, %d' % (x, y))
        clicked_location = True
        display.show_marker(x, y)
        autopilot.set_destination(x, y)

def calculate_control_and_throttle():
    throttle, steering = autopilot.compute_controls(vehicle.x, vehicle.y, vehicle.heading, vehicle.speed)
    vehicle.set_controls(throttle, steering)

def modify_speed(signal):
    global x_speed_modifier
    global y_speed_modifier

    if signal == "+":
        x_speed_modifier += 10
        y_speed_modifier += 10
        display.set_status(f"speed modifiers increased to {x_speed_modifier}")
    
    elif signal == "-":
        x_speed_modifier -= 10
        y_speed_modifier -= 10
        display.set_status(f"speed modifiers decreased to {x_speed_modifier}")

    elif signal == "r":
        x_speed_modifier = 10
        y_speed_modifier = 10
        display.set_status(f"speed modifiers reset back to 10")

    
def on_frame(dt):
    """Called about 60 times per second. dt is the seconds since the last call."""
    if autopilot.has_destination():
        calculate_control_and_throttle()

    if display.keys.up:
        autopilot.set_destination(vehicle.x, vehicle.y - y_speed_modifier)

        if display.keys.down:
            autopilot.set_destination(vehicle.x, vehicle.y + y_speed_modifier)

        if display.keys.right:
            autopilot.set_destination(vehicle.x + x_speed_modifier, vehicle.y - y_speed_modifier)

        if display.keys.left:
            autopilot.set_destination(vehicle.x - x_speed_modifier, vehicle.y - y_speed_modifier)
        
        calculate_control_and_throttle()

    if display.keys.right:
        autopilot.set_destination(vehicle.x + x_speed_modifier, vehicle.y)

        if display.keys.up:
            autopilot.set_destination(vehicle.x + x_speed_modifier, vehicle.y - y_speed_modifier)

        if display.keys.down:
            autopilot.set_destination(vehicle.x + x_speed_modifier, vehicle.y + y_speed_modifier)

        if display.keys.left:
            autopilot.set_destination(vehicle.x - x_speed_modifier, vehicle.y)
        
        calculate_control_and_throttle()

    if display.keys.left:
        autopilot.set_destination(vehicle.x - x_speed_modifier, vehicle.y)

        if display.keys.up:
            autopilot.set_destination(vehicle.x - x_speed_modifier, vehicle.y - y_speed_modifier)

        if display.keys.down:
            autopilot.set_destination(vehicle.x - x_speed_modifier, vehicle.y + y_speed_modifier)

        if display.keys.right:
            autopilot.set_destination(vehicle.x + x_speed_modifier, vehicle.y)

        calculate_control_and_throttle()

    if display.keys.down:
        autopilot.set_destination(vehicle.x, vehicle.y + y_speed_modifier)

        if display.keys.up:
            autopilot.set_destination(vehicle.x, vehicle.y - y_speed_modifier)

        if display.keys.right:
            autopilot.set_destination(vehicle.x + x_speed_modifier, vehicle.y + y_speed_modifier)

        if display.keys.left:
            autopilot.set_destination(vehicle.x - x_speed_modifier, vehicle.y + y_speed_modifier)

        calculate_control_and_throttle()
        
    vehicle.step(dt)
    display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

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

    display.set_status("vehicle located at %d, %d" % (vehicle.x, vehicle.y))

    if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y) :
        autopilot.clear_destination()
        vehicle.set_controls(0, 0)

display.draw_vehicle(450, 300, 0)
display.on_click(handle_click)
display.run(on_frame)
