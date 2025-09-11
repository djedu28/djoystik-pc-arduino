import pygame

try:
    from joystik_map.create_map import load_maps
except Exception:
    from create_map import load_maps


def get_joy_map(controller: pygame.joystick.JoystickType, interative: bool = True):
    print(f"Controller Name: {controller.get_name()}")
    print(f"Number of Axes: {controller.get_numaxes()}")
    print(f"Number of Buttons: {controller.get_numbuttons()}")
    print(f"Number of Hats: {controller.get_numhats()}")
    print(f"guid {controller.get_guid()}")
    # Carrega o mapa do controle
    maps = load_maps()
    ctrl_name = controller.get_name()
    if ctrl_name not in maps:
        # erro
        print("Mapa do controle não encontrado")
        if (interative):
            print("Deseja:")
            print("1 - Usar padrão Xbox360")
            print("2 - Sair")
            choice = input("Escolha uma opção (1/2/3): ")
            if choice == '1':
                return None
            elif choice == '2':
                print("Usando padrão Xbox360.")
                if ("Xbox 360 Controller") in maps:
                    return maps["Xbox 360 Controller"]
                else:
                    print("Mapa Xbox360 não encontrado. Saindo...")
                    exit(1)
        print("Saindo...")
        exit(1)
    ctrl_map = maps[ctrl_name]
    return ctrl_map
