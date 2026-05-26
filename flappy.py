from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import math

# =============WINDOW SETTINGS===============
WIDTH = 800
HEIGHT = 600

# ==========BIRD=================
bird_x = 150
bird_y = 300
bird_velocity = 0
gravity = 0.5
jump_strength = -8

# =============PIPES==================
pipe_width = 80
pipe_gap = 180
pipe_speed = 3

pipes = []

# ============GAME==================
score = 0
high_score = 0

game_state = "start"
# start, playing, game_over

# ============PIPE CREATION==================
def create_pipe():
    return {
        "x": WIDTH,
        "top_height": random.randint(100, 350)
    }


# ==============RESET GAME==================
def reset_game():
    global bird_y
    global bird_velocity
    global score
    global pipes

    bird_y = 300
    bird_velocity = 0
    score = 0

    pipes = [create_pipe()]


# Initial pipe
reset_game()

# ============ TEXT DRAWING================
def draw_text(x, y, text):

    glRasterPos2f(x, y)

    for ch in text:
        glutBitmapCharacter(
            GLUT_BITMAP_HELVETICA_18,
            ord(ch)
        )


# =============DRAW CIRCLE==================
def draw_circle(cx, cy, r):

    glBegin(GL_POLYGON)

    for i in range(100):

        angle = 2 * math.pi * i / 100

        glVertex2f(
            cx + r * math.cos(angle),
            cy + r * math.sin(angle)
        )

    glEnd()


# ============DRAW BIRD===================
def draw_bird():

    glColor3f(1, 1, 0)

    draw_circle(
        bird_x,
        bird_y,
        15
    )


# ================DRAW PIPES==================
def draw_pipes():

    glColor3f(0, 0.8, 0)

    for pipe in pipes:

        # Top Pipe
        glBegin(GL_QUADS)

        glVertex2f(pipe["x"], HEIGHT)
        glVertex2f(pipe["x"] + pipe_width, HEIGHT)

        glVertex2f(
            pipe["x"] + pipe_width,
            HEIGHT - pipe["top_height"]
        )

        glVertex2f(
            pipe["x"],
            HEIGHT - pipe["top_height"]
        )

        glEnd()

        # Bottom Pipe
        bottom_y = HEIGHT - pipe["top_height"] - pipe_gap

        glBegin(GL_QUADS)

        glVertex2f(pipe["x"], bottom_y)

        glVertex2f(
            pipe["x"] + pipe_width,
            bottom_y
        )

        glVertex2f(
            pipe["x"] + pipe_width,
            0
        )

        glVertex2f(
            pipe["x"],
            0
        )

        glEnd()


# ============COLLISION=================
def collision():

    hitbox = 10

    if bird_y < 0 or bird_y > HEIGHT:
        return True

    for pipe in pipes:

        if (
            bird_x + hitbox > pipe["x"]
            and
            bird_x - hitbox < pipe["x"] + pipe_width
        ):

            gap_top = HEIGHT - pipe["top_height"]
            gap_bottom = gap_top - pipe_gap

            if bird_y > gap_top:
                return True

            if bird_y < gap_bottom:
                return True

    return False


# ===============START SCREEN==================
def draw_start_screen():

    glColor3f(1, 1, 1)

    draw_text(
        WIDTH // 2 - 60,
        HEIGHT // 2 + 60,
        "FLAPPY BIRD"
    )

    draw_text(
        WIDTH // 2 - 120,
        HEIGHT // 2,
        "PRESS SPACE TO START"
    )


# =============GAME OVER SCREEN==================
def draw_game_over():

    glColor3f(1, 1, 1)

    draw_text(
        WIDTH // 2 - 60,
        HEIGHT // 2 + 60,
        "GAME OVER"
    )

    draw_text(
        WIDTH // 2 - 40,
        HEIGHT // 2 + 20,
        f"SCORE: {score}"
    )

    draw_text(
        WIDTH // 2 - 40,
        HEIGHT // 2 - 20,
        f"BEST: {high_score}"
    )

    draw_text(
        WIDTH // 2 - 120,
        HEIGHT // 2 - 60,
        "PRESS SPACE TO RESTART"
    )


# ============UPDATE=================
def update(value):

    global bird_y
    global bird_velocity
    global score
    global high_score
    global game_state

    if game_state == "playing":

        # Gravity
        bird_velocity += gravity
        bird_y -= bird_velocity

        # Move pipes
        for pipe in pipes:
            pipe["x"] -= pipe_speed

        # Add new pipe
        if pipes[-1]["x"] < WIDTH - 300:
            pipes.append(create_pipe())

        # Remove old pipe
        if pipes[0]["x"] < -pipe_width:

            pipes.pop(0)
            score += 1

        # Collision
        if collision():

            if score > high_score:
                high_score = score

            game_state = "game_over"

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

# ============KEYBOARD===============
def keyboard(key, x, y):

    global bird_velocity
    global game_state

    if key == b' ':

        if game_state == "start":

            reset_game()
            game_state = "playing"

        elif game_state == "playing":

            bird_velocity = jump_strength

        elif game_state == "game_over":

            reset_game()
            game_state = "playing"

# =========DISPLAY=================
def display():

    glClear(GL_COLOR_BUFFER_BIT)

    # Sky background
    glColor3f(0.53, 0.81, 0.92)

    glBegin(GL_QUADS)

    glVertex2f(0, 0)
    glVertex2f(WIDTH, 0)

    glVertex2f(WIDTH, HEIGHT)
    glVertex2f(0, HEIGHT)

    glEnd()

    if game_state == "start":

        draw_start_screen()

    elif game_state == "playing":

        draw_pipes()
        draw_bird()

        glColor3f(1, 1, 1)

        draw_text(
            20,
            HEIGHT - 30,
            f"Score: {score}"
        )

        draw_text(
            20,
            HEIGHT - 60,
            f"Best: {high_score}"
        )

    elif game_state == "game_over":

        draw_pipes()
        draw_bird()
        draw_game_over()

    glutSwapBuffers()

# ======OPENGL INIT===================
def init():
    glClearColor(
        0.53,
        0.81,
        0.92,
        1
    )

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(
        0,
        WIDTH,
        0,
        HEIGHT
    )

# MAIN

glutInit()

glutInitDisplayMode(
    GLUT_DOUBLE | GLUT_RGB
)

glutInitWindowSize(
    WIDTH,
    HEIGHT
)

glutCreateWindow(
    b"Flappy Bird"
)

init()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutTimerFunc(16, update, 0)
glutMainLoop()