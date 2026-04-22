import socket
import pickle
import pygame
import queue
import threading

# Initialize Pygame
pygame.init()

# Set up the display window
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Obstacle Avoidance Simulation")

# Define movement speed and object parameters
movement_speed = 1  # Adjust speed for movement
object_pos = [400, 300]  # Initial position of the object (center of the screen)
object_size = 50

# Set up the socket server to receive prediction data
host = 'localhost'
port = 12345
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((host, port))
server_socket.listen(1)

print("Waiting for connection...")
conn, addr = None, None

# Create a queue for predictions
prediction_queue = queue.Queue()

# Function to handle incoming predictions in a separate thread
def receive_predictions():
    global conn, addr
    while True:
        if not conn:
            try:
                conn, addr = server_socket.accept()
                conn.setblocking(False)
                print(f"Connected to {addr}")
            except socket.error:
                continue

        try:
            data = conn.recv(1024)
            if data:
                prediction = pickle.loads(data)
                prediction_queue.put(prediction)
        except socket.error:
            continue

# Start the prediction receiving thread
prediction_thread = threading.Thread(target=receive_predictions, daemon=True)
prediction_thread.start()

# Function to handle infinite bounds (loop back)
def apply_infinite_bounds(pos, width, height):
    if pos[0] < 0:
        pos[0] = width
    elif pos[0] > width:
        pos[0] = 0
    if pos[1] < 0:
        pos[1] = height
    elif pos[1] > height:
        pos[1] = 0

# Function to draw a triangle representing direction
def draw_triangle(screen, position, direction):
    x, y = position
    size = 25
    if direction == "Obstacle Left ":
        points = [(x, y), (x - size, y - size), (x - size, y + size)]
    elif direction == "Obstacle Right":
        points = [(x, y), (x + size, y - size), (x + size, y + size)]
    elif direction == "Obstacle Front":
        points = [(x, y), (x - size, y - size), (x + size, y - size)]
    else:
        # Default triangle (stationary)
        points = [(x, y), (x - size, y), (x + size, y)]
    pygame.draw.polygon(screen, (0, 255, 0), points)

# Function to update the object position
def move_object(prediction):
    if prediction == 'Obstacle Left ':
        object_pos[0] += movement_speed
    elif prediction == 'Obstacle Right':
        object_pos[0] -= movement_speed
    elif prediction == 'Obstacle Front':
        object_pos[1] += movement_speed

# Main game loop
running = True
current_prediction = None

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Process the latest prediction
    if not prediction_queue.empty():
        current_prediction = prediction_queue.get_nowait()

    if current_prediction:
        move_object(current_prediction)
        apply_infinite_bounds(object_pos, SCREEN_WIDTH, SCREEN_HEIGHT)  # Infinite bounds logic

    # Render updates
    screen.fill((0, 0, 0))  # Clear screen
    draw_triangle(screen, object_pos, current_prediction)  # Draw direction indicator
    pygame.display.flip()

    # Control frame rate
    pygame.time.Clock().tick(60)  # Adjust for smoother/slower game speed (lower for slower)

# Clean up
if conn:
    conn.close()
server_socket.close()
pygame.quit()





