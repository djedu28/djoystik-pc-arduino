import pygame
pygame.init()
pygame.joystick.init()

joysticks = [pygame.joystick.Joystick(x) for x in range(pygame.joystick.get_count())]

if len(joysticks) > 0:
    controller = joysticks[0]  # Assuming the Xbox 360 controller is the first one
    controller.init()
else:
    print("No joysticks found.")
    # Handle the case where no controller is connected
    exit(1)
    
print(f"Controller Name: {controller.get_name()}")
print(f"Number of Axes: {controller.get_numaxes()}")
print(f"Number of Buttons: {controller.get_numbuttons()}")
print(f"Number of Hats: {controller.get_numhats()}")
print(f"guid {controller.get_guid()}")

# leitura por evento
running = True
while running:
    for event in pygame.event.get():
        # pygame.time.wait(100) # Espera 100 milissegundos para evitar sobrecarregar o sistema
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.JOYBUTTONDOWN:
            # Handle button presses
            if event.button == 0:  # A button
                print("A button pressed")
            elif event.button == 1: # B button
                print("B button pressed")
            elif event.button == 2: # X button
                print("X button pressed")
            elif event.button == 3: # Y button
                print("Y button pressed")
            elif event.button == 4: # L1 button
                print("L1 button pressed")
            elif event.button == 5: # R1 button
                print("R1 button pressed")
            elif event.button == 8: # L3 button
                print("L3 button pressed")
            elif event.button == 9: # R3 button
                print("R3 button pressed")
            else:
                print("JOYBUTTONDOWN", event)
            # ... and so on for other buttons
        elif event.type == pygame.JOYBUTTONUP:
            # Button released
            print(f"Button {event.button} released")
        elif event.type == pygame.JOYAXISMOTION:
            # Handle analog stick and trigger movements
            if event.axis == 0:  # Left Stick X-axis
                print(f"Left Stick X: {event.value}")
            elif event.axis == 1:  # Left Stick Y-axis
                print(f"Left Stick Y: {event.value}")
            elif event.axis == 2:  # Triggers (combined, typically)
                print(f"Triggers: {event.value}")
            else:
                print("JOYAXISMOTION", event)
            # ... and so on for other axes
        elif event.type == pygame.JOYHATMOTION:
            # Handle D-pad input
            if event.hat == 0: # Assuming one hat
                print(f"D-pad: {event.value}") # (x, y) tuple, e.g., (1, 0) for right
        else:
            print("Other event:", event)
