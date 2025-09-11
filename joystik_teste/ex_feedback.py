import pygame

pygame.init()

# Initialize the joystick module
pygame.joystick.init()

# Check for joysticks
if pygame.joystick.get_count() == 0:
    print("No joysticks found.")
else:
    # Get the first joystick
    joystick = pygame.joystick.Joystick(0)
    joystick.init()

    print(f"Initialized joystick: {joystick.get_name()}")

    # Check if the joystick supports rumble
    if hasattr(joystick, "rumble"):
        print("Joystick supports rumble.")
        try:
            # # Start a rumble effect: low frequency (left motor) at 1.0, high frequency (right motor) at 0.5, for 1000ms
            # joystick.rumble(1, 0.5,1)
            # print("Rumble initiated for 1 second.")
            # pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            # joystick.rumble(0.2, 0.5, 1)
            # print("Rumble initiated for 1 second.")
            # pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            # joystick.rumble(0.5, 0.5, 1)
            # print("Rumble initiated for 1 second.")
            # pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            # joystick.rumble(0.8, 0.5, 1)
            # print("Rumble initiated for 1 second.")
            # pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            # joystick.rumble(1, 0, 1)
            # print("Rumble initiated for 1 second.")
            # pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            joystick.rumble(.5, 0, 1)
            print("Rumble initiated for 1 second.")
            pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            joystick.rumble(0, .5, 1)
            print("Rumble initiated for 1 second.")
            pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            joystick.rumble(0.5, 0.5, 1)
            print("Rumble initiated for 1 second.")
            pygame.time.wait(1500)  # Wait a bit longer to observe the rumble

            # Stop the rumble effect
            joystick.stop_rumble()
            print("Rumble stopped.")

        except pygame.error as e:
            print(f"Error during rumble: {e}")
    else:
        print("Joystick does not support rumble via pygame.joystick.rumble().")

pygame.quit()
