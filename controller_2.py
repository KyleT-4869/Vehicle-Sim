from autopilot import Autopilot
from display import Display
from vehicle import Vehicle

def init():
    display = Display("car")

    if display.keys.is_down('r'):
        pass

    vehicle = Vehicle("car")
    autopilot = Autopilot()

    def on_frame(dt):
        display.draw_vehicle(450, 300, 0)

    display.run(on_frame)

init()
