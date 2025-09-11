import time
import pygame

from joystik_map.get_joy_map import get_joy_map


def get_joy_key_pressed(joystick, time_seg: int = 10):
    """Retorna a tecla pressionada do joystick ou None se nenhuma tecla for pressionada em 10 segundos."""
    joystick.init()
    running = True
    time_init = time.time()

    ctrl_map = get_joy_map(joystick)
    CTRL_MAP_REVERSE = {str(v): k for k, v in ctrl_map.items()}
    while running:
        if (time.time() - time_init) > time_seg:
            print("tempo esgotado")
            return None
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.instance_id != joystick.get_id():
                continue  # ignora eventos de outros controles
            elif event.type == pygame.JOYAXISMOTION:
                key = ["axis", event.button]
                if key in CTRL_MAP_REVERSE:
                    axis_name = CTRL_MAP_REVERSE[key]
                    print(f"{axis_name} -> {event.value:.2f}")
                    return (axis_name, event.value)
            elif event.type == pygame.JOYBUTTONUP:  # botão liberado
                key = ["button", event.button]
                if key in CTRL_MAP_REVERSE:
                    name = CTRL_MAP_REVERSE[key]
                    print(f"Botão '{name}' liberado")
                continue
            elif event.type == pygame.JOYBUTTONDOWN:  # botão apertado
                key = ["button", event.button]
                if key in CTRL_MAP_REVERSE:
                    name = CTRL_MAP_REVERSE[key]
                    print(f"Button '{name}' apertado")
                    return (name, event.value)
            elif event.type == pygame.JOYHATMOTION:
                # Handle D-pad input
                if event.hat == 0:  # Assuming one hat
                    key = ["hat", event.value]
                    if key not in CTRL_MAP_REVERSE:
                        if event.value == [0, 0]:
                            continue  # ignora centro
                        if event.value[0] != 0 and event.value[1] != 0:
                            # continue # ignora diagonais
                            # coleta o primeiro valor valido
                            key = ["hat", [event.value[0], 0]]
                        print(f"D-pad '{name}' -> {event.value}")
                    if key in CTRL_MAP_REVERSE:
                        name = CTRL_MAP_REVERSE[key]
                        return (name, 1)
                    # else:
                    #     print(f"D-pad -> {event.value}")
