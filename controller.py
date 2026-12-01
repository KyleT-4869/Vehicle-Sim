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
AT_REST = True

x_units = 50
y_units = 50
queue = deque()
out_of_bounds_option = 1

display = Display(VEHICLE_TYPE)
vehicle = Vehicle(VEHICLE_TYPE)
autopilot = Autopilot()

def calculate_control_and_throttle():
    throttle, steering = autopilot.compute_controls(vehicle.x, vehicle.y, vehicle.heading, vehicle.speed)
    vehicle.set_controls(throttle, steering)

def modify_units_movement(signal):
    global x_units
    global y_units
    
    if signal == "+":
        x_units += 10
        y_units += 10
    
    elif signal == "-":
        x_units -= 10
        y_units -= 10

    elif signal == "r":
        x_units = 10
        y_units = 10

def out_of_bounds_handler():
    handle_right_boundary = 0
    handle_left_boundary = 0
    handle_top_boundary = 0
    handle_bottom_boundary = 0

    # Normal
    if out_of_bounds_option == 1:
        handle_right_boundary = 900
        handle_bottom_boundary = 600
    # Snake game 
    elif out_of_bounds_option == 2:
        handle_left_boundary = 900
        handle_top_boundary = 600

    if vehicle.x > 900:
        vehicle.place(handle_right_boundary, vehicle.y)

    if vehicle.x < 0:
        vehicle.place(handle_left_boundary, vehicle.y)

    if vehicle.y > 600:
        vehicle.place(vehicle.x, handle_bottom_boundary)

    if vehicle.y < 0:
        vehicle.place(vehicle.x, handle_top_boundary)
    

def interpret_movement_control(directions):
    temp_x = 0
    temp_y = 0

    if directions["up"]:
        temp_y = -abs(y_units)

    if directions["down"]:
        temp_y = temp_y + y_units

    if directions["right"]:
        temp_x = x_units

    if directions["left"]:
        temp_x = temp_x + -abs(x_units)

    # Set the destination of the vehicle
    autopilot.set_destination(vehicle.x + temp_x, vehicle.y + temp_y)

def translate_movement_control():
    # [up, down, left, right]
    directions = {"up": False, "down": False, "left": False, "right": False}

    if display.keys.up:
        directions["up"] = True

    if display.keys.down:
        directions["down"] = True

    if display.keys.left:
        directions["left"] = True

    if display.keys.right:
        directions["right"] = True

    return directions


def handle_click(x, y):
    global out_of_bounds_option

    if display.keys.is_down("q"):
        modify_units_movement("+")
        display.set_status(f"{VEHICLE_TYPE} moving by {x_units:.0f} x units, and {y_units:.0f} y units")

    elif display.keys.is_down("e"):
        modify_units_movement("-")
        display.set_status(f"{VEHICLE_TYPE} moving by {x_units:.0f} x units, and {y_units:.0f} y units")

    elif display.keys.is_down("ctrl"):
        queue.append((x, y))

    elif display.keys.is_down("c"):
        queue.clear() 

    elif display.keys.is_down("b"):
        if out_of_bounds_option == 2:
            out_of_bounds_option = 1
        else:
            out_of_bounds_option += 1

    else:
        display.show_marker(x, y)
        autopilot.set_destination(x, y)


def on_frame(dt):
    global queue
    global AT_REST

    report = ""

    if AT_REST:
        # Check for movement key input
        if display.keys.up or display.keys.down or display.keys.left or display.keys.right:
            AT_REST = False

        # Check if queue has any destination
        if len(queue) != 0:
            AT_REST = False

        # Check for mouse click movement
        if autopilot.has_destination():
            AT_REST = False

    if not AT_REST:
        # Check if vehicle has destination, either from mouse click or previous frame movement control
        if autopilot.has_destination():
            calculate_control_and_throttle()

        if display.keys.up or display.keys.down or display.keys.right or display.keys.left:
            interpret_movement_control(translate_movement_control())
            calculate_control_and_throttle()

        if len(queue) != 0 and not display.keys.is_down("ctrl") and not autopilot.has_destination():        
            x, y = queue.popleft()
            display.show_marker(x, y)
            autopilot.set_destination(x, y)
            report += f"{VEHICLE_TYPE} is moving to {x}, {y}"
            calculate_control_and_throttle()

        vehicle.step(dt)

        out_of_bounds_handler()

        display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

        report += f"{VEHICLE_TYPE} is travelling at {vehicle.speed:.0f} speed\n"
        report += f"{VEHICLE_TYPE} moving by {x_units:.0f} x units, and {y_units:.0f} y units"    
        display.set_status(report)

        if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
            vehicle.stop()
            autopilot.clear_destination()
            display.hide_marker()
            AT_REST = True

display.draw_vehicle(450, 300, 0)
display.on_click(handle_click)
display.run(on_frame)
