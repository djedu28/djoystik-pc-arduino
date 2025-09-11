import pygame
import json
import os

MAP_FILE = "controller_maps.json"


def load_maps():
    if os.path.exists(MAP_FILE):
        with open(MAP_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_maps(maps):
    with open(MAP_FILE, "w", encoding="utf-8") as f:
        json.dump(maps, f, indent=4, ensure_ascii=False)


def get_id(joystick: pygame.joystick.JoystickType):
    # leitura por evento
    running = True
    while running:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            return (None, "")
        for event in pygame.event.get():
            # pygame.time.wait(100) # Espera 100 milissegundos para evitar sobrecarregar o sistema
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.JOYBUTTONDOWN:
                return ("button", event.button)
            if event.type == pygame.JOYBUTTONUP:
                pass
            elif event.type == pygame.JOYHATMOTION:
                # Handle D-pad input
                if event.hat == 0: # Assuming one hat
                    return ("hat", event.value)
            elif event.type == pygame.JOYAXISMOTION:
                if abs(event.value) > 0.7:
                    # aguardar o retorno ao centro
                    print("aguardar o retorno ao centro")
                    while True:
                        pygame.event.pump()
                        axis_value = joystick.get_axis(event.axis)
                        if (axis_value) < 0.3:
                            break
                    return ("axis", event.axis)
            else:
                print("\t\tget_id: event", event)


def main():
    pygame.init()
    pygame.joystick.init()
    if pygame.joystick.get_count() == 0:
        print("Nenhum controle conectado.")
        return

    joystick = pygame.joystick.Joystick(0)
    joystick.init()
    name = joystick.get_name()
    print(f"Configurando mapa para: {name}")

    # Padrão Xbox360
    keys = [
        "A",
        "B",
        "X",
        "Y",
        "LB",
        "RB",
        "BACK",
        "START",
        "PAD_UP",
        "PAD_D",
        "PAD_L",
        "PAD_R",
        "LEFT_STICK_PRESS",
        "RIGHT_STICK_PRESS",
        "LEFT_STICK_X",
        "LEFT_STICK_Y",
        "RIGHT_STICK_X",
        "RIGHT_STICK_Y",
        "LEFT_TRIGGER",
        "RIGHT_TRIGGER",
    ]

    mapping = {}
    print("Pressione o botão correspondente para cada função:")
    for key in keys:
        print(f"\nPressione o botão/eixo para: {key}")
        mapped = None
        while mapped is None:
            pygame.event.pump()
            mapped = get_id(joystick)
            if mapped is None:
                pass
            if mapped[0] is None:
                print("botão/eixo ignorado pelo usuário.")
                mapped = None
                break
            if mapped in [v for v in mapping.values()]:
                print("Já mapeado, escolha outro.")
                print(f"\nPressione o botão/eixo para: {key}")
                mapped = None
                continue
            if mapped[0] == "button":
                print(f"Detectado botão {mapped[1]}")
                break
            if mapped[0] == "axis":
                print(f"Detectado eixo {mapped[1]}")
                break
        mapping[key] = mapped
    maps = load_maps()
    maps[name] = mapping
    save_maps(maps)
    print(f"Mapa salvo em {MAP_FILE}")


if __name__ == "__main__":
    main()
