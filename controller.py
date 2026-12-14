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
from state import State, MovementState
from report import Report
from nav_assist import NavAssist

# Pick one: 'car', 'boat', 'drone', or 'submarine'.
VEHICLE_TYPE = "car"

# Variable to keep track of what out of bounds handling method is being used
out_of_bounds_option = 1

# Variable to keep track of what manual control is being used.
manual_control_option = 1

# Variable to keep track of the presence of key presses in the last frame
previously_pressed = False

report = Report()
state = State()
display = Display(VEHICLE_TYPE)
vehicle = Vehicle(VEHICLE_TYPE)
autopilot = Autopilot()
nav_assist = NavAssist()

# This function calculate the control and throttle needed to get to the set destination
def calculate_control_and_throttle():
    throttle, steering = autopilot.compute_controls(vehicle.x, vehicle.y, vehicle.heading, vehicle.speed)
    vehicle.set_controls(throttle, steering)

# This function is handle when the vehicle goes out of bounds, out_of_bounds_option decide which method to use.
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
    

# This function work out the destination the user wanted to go to based on the passed in dictionary of the 4 movement direction.
def execute_movement_control_assisted(directions):
    temp_x = 0
    temp_y = 0

    if directions["up"]:
        temp_y = -abs(nav_assist.get_y_offset())

    if directions["down"]:
        temp_y = temp_y + nav_assist.get_y_offset()

    if directions["right"]:
        temp_x = nav_assist.get_x_offset()

    if directions["left"]:
        temp_x = temp_x + -abs(nav_assist.get_x_offset())

    # Set the destination of the vehicle
    autopilot.set_destination(vehicle.x + temp_x, vehicle.y + temp_y)


def execute_movement_control_manual(directions):
    throttle = 0
    steering = 0

    if directions["up"]:
        throttle += 0.1

    if directions["down"]:
        throttle += -0.1

    if directions["right"]:
        steering += 0.1

    if directions["left"]:
        steering += -0.1

    nav_assist.set_steering(steering)
    nav_assist.set_throttle(throttle)

    vehicle.set_controls(throttle, steering)

def set_manual_control():
    if manual_control_option == 1:
        state_transition_handler(MovementState.KEY_MOVEMENT)

    elif manual_control_option == 2:
        state_transition_handler(MovementState.FULL_MANUAL)

# The function convert the key presses by the user into boolean value then return a dict of those value.
def translate_movement_control():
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

# This function handle the transition between states, and also the necessary clean up when moving from one state to another.
def state_transition_handler(next_state):
    if state.get_current_state() == next_state:
        return
    
    else:
        state.set_state(next_state)

        if state.is_QUEUE_MOVEMENT(True) or state.is_CLICK_MOVEMENT(True):
            display.hide_marker()

        vehicle.stop()
        autopilot.clear_destination()

# This function move the vehicle to the destination that was set, it receives dt from on_frame()
def move_vehicle(dt):
    vehicle.step(dt)

    out_of_bounds_handler()

    display.draw_vehicle(vehicle.x, vehicle.y, vehicle.heading)

    if not state.is_RETRACE_MOVEMENT():
        nav_assist.add_to_visited((vehicle.x, vehicle.y))

    report_status()

# This function display the status and general messages to the user.
def report_status():
    vehicle_status = ""

    if state.is_AT_REST():
        vehicle_status += f"{VEHICLE_TYPE} is at rest\n"

    else:
        vehicle_status += f"Speed of {VEHICLE_TYPE}: {vehicle.speed:.0f}\n"
        
        if state.is_KEY_MOVEMENT():
            vehicle_status += f"{VEHICLE_TYPE} movement target offsets: X={nav_assist.get_x_offset():.0f}, Y={nav_assist.get_y_offset():.0f}\n"

        elif state.is_CLICK_MOVEMENT() or state.is_QUEUE_MOVEMENT():
            
            if autopilot.has_destination():
                x, y = autopilot.destination
                vehicle_status += f"{VEHICLE_TYPE} is travelling to {x}, {y}\n"


        elif state.is_FULL_MANUAL():
            vehicle_status += f"{VEHICLE_TYPE} is being controlled fully manually\n"
            vehicle_status += f"{VEHICLE_TYPE}'s throttle: {nav_assist.get_throttle()}\n"
            vehicle_status += f"{VEHICLE_TYPE}'s steering: {nav_assist.get_steering()}\n"

        elif state.is_RETRACE_MOVEMENT():
            x, y = autopilot.destination
            vehicle_status += f"{VEHICLE_TYPE} is retracing it's movement\n"
            vehicle_status += f"{VEHICLE_TYPE} is travelling to {x:.0f}, {y:.0f}\n"

    report.set_vehicle_status(vehicle_status)

    display.set_status(report.compile_report())

# This function handle user mouse click, will execute different function based on different keys and click combination.
def handle_click(x, y):
    global out_of_bounds_option
    global manual_control_option

    if display.keys.is_down("q"):
        nav_assist.modify_x_y("+")
        report.set_general_message(f"{VEHICLE_TYPE} movement target offsets increased to: X = {nav_assist.get_x_offset():.0f}, Y = {nav_assist.get_y_offset():.0f}\n")

    elif display.keys.is_down("e"):
        nav_assist.modify_x_y("-")
        report.set_general_message(f"{VEHICLE_TYPE} movement target offsets decreased to: X = {nav_assist.get_x_offset():.0f}, Y = {nav_assist.get_y_offset():.0f}\n")
        
    elif display.keys.is_down("ctrl"):
        nav_assist.add_to_destination_queue((x, y))
        report.set_general_message(f"Point ({x}, {y}) added to queue\n")

    elif display.keys.is_down("c"):
        
        if display.keys.is_down("x") and display.keys.is_down("v"):
            report.set_general_message(f"Command not accepted\n")

        elif display.keys.is_down("x"):
            
            if autopilot.has_destination() and state.is_QUEUE_MOVEMENT():
                autopilot.clear_destination()

            nav_assist.clear_destination_queue()

            report.set_general_message(f"Queue has been cleared\n")

        elif display.keys.is_down("v"):
            
            if autopilot.has_destination() and state.is_RETRACE_MOVEMENT():
                autopilot.clear_destination()

            nav_assist.clear_visited()

            report.set_general_message(f"Movement data has been cleared\n")
    
    elif display.keys.is_down("space"):
        
        if state.is_KEY_MOVEMENT() or state.is_FULL_MANUAL():
            report.set_general_message(f"{VEHICLE_TYPE} is being manually controlled\n")
        
        else:
            state_transition_handler(MovementState.QUEUE_MOVEMENT)

    elif display.keys.is_down("z"):
        
        if state.is_KEY_MOVEMENT() or state.is_FULL_MANUAL():
            report.set_general_message(f"{VEHICLE_TYPE} is being manually controlled\n")

        else:
            state_transition_handler(MovementState.RETRACE_MOVEMENT)

    elif display.keys.is_down("m"):
        if manual_control_option == 2:
            manual_control_option = 1
            report.set_general_message("Manual control type: Assisted\n")
        
        else:
            manual_control_option += 1
            report.set_general_message("Manual control type: Full Manual\n")

    elif display.keys.is_down("b"):
        
        if out_of_bounds_option == 2:
            out_of_bounds_option = 1
        
        else:
            out_of_bounds_option += 1

        if out_of_bounds_option == 1:
            report.set_general_message(f"{VEHICLE_TYPE} will now stop at the boundaries.\n")

        elif out_of_bounds_option == 2:
            report.set_general_message(f"{VEHICLE_TYPE} will be placed in the opposite direction at the boundaries\n")

    else:
        
        if state.is_KEY_MOVEMENT() or state.is_FULL_MANUAL():
            report.set_general_message(f"{VEHICLE_TYPE} is being manually controlled.\n")
        
        else:
            state_transition_handler(MovementState.CLICK_MOVEMENT)
            display.show_marker(x, y)
            autopilot.set_destination(x, y)
    
def on_frame(dt):
    global previously_pressed

    currently_pressed = (
        display.keys.up
        or display.keys.down
        or display.keys.right
        or display.keys.left
    )

    if state.is_AT_REST():
        report_status()
        
        if currently_pressed:
            set_manual_control()

    if not state.is_AT_REST():
        
        if state.is_KEY_MOVEMENT() or state.is_FULL_MANUAL():
            
            if previously_pressed and not currently_pressed:
                state_transition_handler(MovementState.AT_REST)
            
            else:
                
                if currently_pressed:
                    if state.is_FULL_MANUAL():
                        execute_movement_control_manual(translate_movement_control())

                    else:
                        execute_movement_control_assisted(translate_movement_control())
                        calculate_control_and_throttle()

                move_vehicle(dt)

                if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
                    state_transition_handler(MovementState.AT_REST)

        if state.is_CLICK_MOVEMENT():
            
            if currently_pressed:
                set_manual_control()

            else: 
                
                if autopilot.has_destination():
                    calculate_control_and_throttle()

                move_vehicle(dt)

                if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
                    state_transition_handler(MovementState.AT_REST)

        if state.is_QUEUE_MOVEMENT():

            if currently_pressed:
                set_manual_control()
            
            else:

                if nav_assist.get_destination_queue_length() == 0 and not autopilot.has_destination():
                    state_transition_handler(MovementState.AT_REST)
                    report.set_general_message("Queue is empty\n")

                else:
                    
                    if not autopilot.has_destination():
                        x, y = nav_assist.get_destination_from_queue()
                        display.show_marker(x, y)
                        autopilot.set_destination(x, y)
                                        
                    calculate_control_and_throttle()
                    move_vehicle(dt)

                    if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
                        nav_assist.remove_from_destination_queue()
                        vehicle.stop()
                        autopilot.clear_destination()
                        display.hide_marker()

        if state.is_RETRACE_MOVEMENT():
            
            if currently_pressed:
                set_manual_control()

            else:
                
                if nav_assist.get_visited_length() == 0 and not autopilot.has_destination():
                    state_transition_handler(MovementState.AT_REST)
                    report.set_general_message(f"{VEHICLE_TYPE} has finished retracing it's step")

                else:
                    
                    if not autopilot.has_destination():
                        x, y = nav_assist.get_destination_from_visited()
                        autopilot.set_destination(x, y)

                    calculate_control_and_throttle()
                    move_vehicle(dt)

                    if autopilot.has_destination() and autopilot.has_arrived(vehicle.x, vehicle.y):
                        nav_assist.remove_from_visited()

                        if nav_assist.get_visited_length() != 0:
                            x,y = nav_assist.get_destination_from_visited()
                            autopilot.set_destination(x, y)
                        
                        else:
                            vehicle.stop()
                            autopilot.clear_destination()
    
    previously_pressed = currently_pressed
        
display.draw_vehicle(450, 300, 0)
display.on_click(handle_click)
display.run(on_frame)
