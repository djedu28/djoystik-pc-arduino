import pygame
import json
import os

MAP_FILE = "controller_maps.json"  # ajuste o caminho conforme necessário


def load_maps():
    if os.path.exists(MAP_FILE):
        with open(MAP_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


pygame.init()
pygame.joystick.init()

joysticks = [pygame.joystick.Joystick(x) for x in range(pygame.joystick.get_count())]

if len(joysticks) > 0:
    controller = joysticks[0]
    controller.init()
else:
    print("No joysticks found.")
    exit(1)

print(f"Controller Name: {controller.get_name()}")
print(f"Number of Axes: {controller.get_numaxes()}")
print(f"Number of Buttons: {controller.get_numbuttons()}")
print(f"Number of Hats: {controller.get_numhats()}")
print(f"guid {controller.get_guid()}")

# Carrega o mapa do controle
maps = load_maps()
ctrl_name = controller.get_name()
if ctrl_name in maps:
    ctrl_map = maps[ctrl_name]
    # Obtém os índices dos eixos
    LX = ctrl_map["LEFT_STICK_X"][1] if ctrl_map["LEFT_STICK_X"][0] == "axis" else None
    LY = ctrl_map["LEFT_STICK_Y"][1] if ctrl_map["LEFT_STICK_Y"][0] == "axis" else None
    RX = ctrl_map["RIGHT_STICK_X"][1] if ctrl_map["RIGHT_STICK_X"][0] == "axis" else None
    RY = ctrl_map["RIGHT_STICK_Y"][1] if ctrl_map["RIGHT_STICK_Y"][0] == "axis" else None
    print(f"Mapeamento detectado: LX={LX}, LY={LY}, RX={RX}, RY={RY}")
    # GATILHOS
    LT, RT = ctrl_map["LEFT_TRIGGER"][1] if ctrl_map["LEFT_TRIGGER"][0] == "axis" else None, \
             ctrl_map["RIGHT_TRIGGER"][1] if ctrl_map["RIGHT_TRIGGER"][0] == "axis" else None
    print(f"Mapeamento GATILHOS: LT={LT}, RT={RT}")
    # obtem os indices dos botões do D-pad
    PAD_UP = ctrl_map["PAD_UP"] if ctrl_map["PAD_UP"] else None
    PAD_D = ctrl_map["PAD_D"] if ctrl_map["PAD_D"] else None
    PAD_L = ctrl_map["PAD_L"] if ctrl_map["PAD_L"] else None
    PAD_R = ctrl_map["PAD_R"] if ctrl_map["PAD_R"] else None
    print(f"Mapeamento detectado: PAD_UP={PAD_UP}, PAD_D={PAD_D}, PAD_L={PAD_L}, PAD_R={PAD_R}")
else:
    print("Mapa do controle não encontrado. Usando padrão Xbox360.")
    LX, LY, RX, RY = 0, 1, 4, 3  # padrão Xbox360
    LT, RT = 2, 5  # gatilhos
    PAD_UP, PAD_D, PAD_L, PAD_R = ('hat',(1,0)), ('hat',(-1,0)), ('hat',(0,-1)), ('hat',(0.1))

all_axis = [k[1] for k in ctrl_map.values() if [k[0]] == "axis"]
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.JOYAXISMOTION:
            if event.axis in all_axis:
                axis_name = [k for k, v in ctrl_map.items() if v == ["axis", event.axis]][0]
                print(f"{axis_name} moved to {event.value:.2f}")
        elif event.type == pygame.JOYBUTTONDOWN:
            pass
            # print(f"Button {event.button} pressed")
        elif event.type == pygame.JOYBUTTONUP:
            if ["button", event.button] in ctrl_map.values():
                key = [k for k, v in ctrl_map.items() if v == ["button", event.button]][0]
                print(f"Button '{key}' released")
            else:
                print(f"Button {event.button} released")
        elif event.type == pygame.JOYHATMOTION:
            # Handle D-pad input
            if event.hat == 0:  # Assuming one hat
                if ["hat", event.value] in ctrl_map.values():
                    key = [k for k, v in ctrl_map.items() if v == ["hat", event.value]][0]
                    print(f"D-pad '{key}' moved to {event.value}")
                else:
                    print(f"D-pad moved to {event.value}")
