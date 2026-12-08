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
from state import State
from report import Report

# Pick one: 'car', 'boat', 'drone', or 'submarine'.
VEHICLE_TYPE = "car"

x_units = 50
y_units = 50
queue = deque()
out_of_bounds_option = 1
previously_pressed = False

report = Report()
state = State()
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
    

def execute_movement_control(directions):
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
    global notifications

    if display.keys.is_down("q"):
        modify_units_movement("+")

    elif display.keys.is_down("e"):
        modify_units_movement("-")

    elif display.keys.is_down("ctrl"):
        queue.append((x, y))
        report.set_general_message(f"Point ({x}, {y}) added to queue\n")

    elif display.keys.is_down("c"):
        queue.clear()
        report.set_general_message(f"Queue has been cleared\n")

    elif display.keys.is_down("space"):
        state.set_QUEUE_MOVEMENT()

    elif display.keys.is_down("b"):
        if out_of_bounds_option == 2:
            out_of_bounds_option = 1
        else:
            out_of_bounds_option += 1

    else:
        state.set_CLICK_MOVEMENT()
        display.show_marker(x, y)
        autopilot.set_destination(x, y)

def report_status():
    vehicle_status = ""

    if state.is_AT_REST():
        vehicle_status += f"{VEHICLE_TYPE} is at rest\n"

    else:
        vehicle_status += f"Speed of {VEHICLE_TYPE}: {vehicle.speed:.0f}\n"
        
        if state.is_KEY_MOVEMENT():
            vehicle_status += f"{VEHICLE_TYPE} is moving by {x_units:.0f} x units, {y_units:.0f} y units\n"

        elif state.is_CLICK_MOVEMENT() or state.is_QUEUE_MOVEMENT():
            if autopilot.has_destination():
                x, y = autopilot.destination
                vehicle_status += f"{VEHICLE_TYPE} is travelling to {x}, {y}\n"

    report.set_vehicle_status(vehicle_status)

    display.set_status(report.compile_report())

def move_vehicle(dt):
    vehicle.step(dt)

    out_of_bounds_handler()

    display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

    report_status()

    
def on_frame(dt):
    global queue
    global previously_pressed
    global notifications

    currently_pressed = (
        display.keys.up
        or display.keys.down
        or display.keys.right
        or display.keys.left
    )

    if state.is_AT_REST():
        vehicle.stop()
        autopilot.clear_destination()
        report_status()
        
        if currently_pressed:
            state.set_KEY_MOVEMENT()

    if not state.is_AT_REST():
        if state.is_KEY_MOVEMENT():
            if previously_pressed and not currently_pressed:
                previously_pressed = currently_pressed
                state.set_AT_REST()
                report_status()
            
            else:
                if currently_pressed:
                    execute_movement_control(translate_movement_control())
                    calculate_control_and_throttle()

                previously_pressed = currently_pressed

                move_vehicle(dt)

                if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
                    state.set_AT_REST()

        if state.is_CLICK_MOVEMENT():
            if currently_pressed:
                state.set_KEY_MOVEMENT()

            else: 
                if autopilot.has_destination():
                    calculate_control_and_throttle()

                move_vehicle(dt)

                if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
                    display.hide_marker()
                    state.set_AT_REST()

        if state.is_QUEUE_MOVEMENT():
            if currently_pressed:
                state.set_KEY_MOVEMENT()
            
            else:
                if len(queue) == 0 and not autopilot.has_destination():
                    state.set_AT_REST()
                    report.set_general_message("Queue is empty\n")

                else:
                    if not autopilot.has_destination():
                        x, y = queue.popleft()
                        display.show_marker(x, y)
                        autopilot.set_destination(x, y)
                                        
                    calculate_control_and_throttle()
                    move_vehicle(dt)

                    if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
                        vehicle.stop()
                        autopilot.clear_destination()
                        display.hide_marker()

display.draw_vehicle(450, 300, 0)
display.on_click(handle_click)
display.run(on_frame)
