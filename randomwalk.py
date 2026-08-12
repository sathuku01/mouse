import math
import random
import time
from Xlib import display as xdisplay, X
from Xlib.ext import xtest

_disp = xdisplay.Display()
width, height = _disp.screen().root.get_geometry().width, _disp.screen().root.get_geometry().height

# Target location
widthto, heightto = width * 0.6, height/height

def move_cursor(x, y):
    xtest.fake_input(_disp, X.MotionNotify, x=round(x), y=round(y))
    _disp.flush()

def check_at_target(x, y):

    min_val = int(width * 0.65)
    max_val = int(width * 0.75)

    newwidth = random.randint(min_val, max_val)
    return newwidth


def random_walk_to():
    global widthto
    # print(f"Screen width: {width}")
    # print(f"Screen height: {height}")

    ptr = _disp.screen().root.query_pointer()
    x, y = ptr.root_x, ptr.root_y

    if x == widthto:
        widthto = check_at_target(x, y)

    # Brownian motion settings
    max_step = 15
    min_step = 2

    max_noise = 8
    min_noise = 1

    # Velocity for smoother Brownian movement
    vx, vy = 0, 0

    while True:

        dx = widthto - x
        dy = heightto - y

        distance = math.hypot(dx, dy)

        # Stop when close enough
        if distance < 3:
            move_cursor(widthto, heightto)
            break

        # Normalize distance (0 -> 1)
        factor = min(distance / max(width, height), 1)

        # Adaptive attraction strength
        step = min_step + (max_step - min_step) * factor

        # Adaptive Brownian noise
        noise = min_noise + (max_noise - min_noise) * factor

        # Direction toward target
        direction_x = dx / distance
        direction_y = dy / distance

        # Attraction force
        drift_x = direction_x * step
        drift_y = direction_y * step

        # Brownian random movement
        brownian_x = random.gauss(0, noise)
        brownian_y = random.gauss(0, noise)

        # Add forces to velocity
        vx += drift_x + brownian_x
        vy += drift_y + brownian_y

        # Damping to prevent runaway speed
        vx *= 0.75
        vy *= 0.75

        # Update position
        x += vx
        y += vy

        # Keep inside screen boundaries
        x = max(0, min(width - 1, x))
        y = max(0, min(height - 1, y))

        move_cursor(x, y)

        # Timing variation
        time.sleep(random.uniform(0.02, 0.08))


if __name__ == "__main__":
    random_walk_to()