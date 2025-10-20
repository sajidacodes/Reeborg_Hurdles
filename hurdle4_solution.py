# Hurdle 4 Solution - Reeborg's World
# -----------------------------------
# This program helps Reeborg solve variable-height hurdles.
# It uses a smart jump() function that adapts to wall height.

def turn_right():
    """Turn the robot right by turning left three times."""
    turn_left()
    turn_left()
    turn_left()

def jump():
    """Climb over walls of different heights until a path is clear."""
    turn_left()
    move()
    while wall_on_right():
        move()
    turn_right()
    move()
    turn_right()
    while front_is_clear():
        move()
    turn_left()

# Main loop: move or jump until Reeborg reaches the goal.
while not at_goal():
    if front_is_clear():
        move()
    else:
        jump()