import sys
import time
import pygame

try:
    from joystik_map.get_joy_map import get_joy_map
except Exception:
    from get_joy_map import get_joy_map


class ControllerReader:

    def __init__(self, DEBUGGER=False):
        self.DEBUGGER = DEBUGGER
        pygame.init()
        pygame.joystick.init()
        self.joystick = None

        # Verifica se há algum controle conectado
        if pygame.joystick.get_count() > 0:
            self.joystick = pygame.joystick.Joystick(0)
        else:
            self.DEBUGGER and print("Nenhum controle detectado!")
            sys.exit(1)

        # Configurações do joystick
        self.joystick.init()
        self.ctrl_map = get_joy_map(self.joystick)
        self.ctrl_map_reverse = {tuple(v): k for k, v in self.ctrl_map.items()}

    def get_joy_key_pressed(self, time_seg: int = 10):
        """Retorna a tecla pressionada do joystick ou None se nenhuma tecla for pressionada em 10 segundos."""
        self.joystick.init()
        running = True
        time_init = time.time()
        while running:
            if  (time.time() - time_init) > time_seg:
                self.DEBUGGER and print("tempo esgotado")
                return None
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                # if event.guid != self.joystick.get_id():
                #     continue # ignora eventos de outros controles
                elif event.type == pygame.JOYAXISMOTION:
                    key = ("axis", event.axis)
                    if key in self.ctrl_map_reverse:
                        axis_name = self.ctrl_map_reverse[key]
                        value = self.joystick.get_axis(event.axis)
                        self.DEBUGGER and print(f"{axis_name} -> {value:.2f}")
                        return (axis_name, value)
                elif event.type == pygame.JOYBUTTONUP: # botão liberado
                    key = ("button", event.button)
                    if key in self.ctrl_map_reverse:
                        name = self.ctrl_map_reverse[key]
                        self.DEBUGGER and print(f"Botão '{name}' liberado")
                    continue
                elif event.type == pygame.JOYBUTTONDOWN: # botão apertado
                    key = ("button", event.button)
                    if key in self.ctrl_map_reverse:
                        name = self.ctrl_map_reverse[key]
                        self.DEBUGGER and print(f"Button '{name}' apertado")
                        return (name, 1)
                elif event.type == pygame.JOYHATMOTION:
                    # Handle D-pad input
                    if event.hat == 0:  # Assuming one hat
                        key = ("hat", event.value)
                        if key not in self.ctrl_map_reverse:
                            if (event.value == [0,0]):
                                continue # ignora centro
                            if (event.value[0] != 0  and event.value[1] != 0):
                                # continue # ignora diagonais
                                # coleta o primeiro valor valido
                                key = ("hat", [event.value[0], 0])
                            self.DEBUGGER and print(f"D-pad '{name}' -> {event.value}")
                        if key in self.ctrl_map_reverse:
                            name = self.ctrl_map_reverse[key]
                            return (name, 1)
                        # else:
                        #     self.DEBUGGER and print(f"D-pad -> {event.value}")

    def get_button_state(self, button_name: str) -> bool:
        """Retorna o estado (pressionado ou não) do botão do joystick."""
        if button_name not in self.ctrl_map:
            self.DEBUGGER and print(f"Botão '{button_name}' não encontrado no mapa do controle.")
            return None
        button_type = self.ctrl_map[button_name][0]
        button_index = self.ctrl_map[button_name][1]
        if (button_type == "button"):
            return self.joystick.get_button(button_index) == 1
        elif (button_type == "hat"):
            hat_value = self.joystick.get_hat(0)  # Assuming one hat
            expected_value = button_index[1]
            value = None
            if (button_index[0]!=0):
                value = hat_value[0]
            if (button_index[1]!=0):
                value = hat_value[1]
            return expected_value == value

    def get_axis_value(self, axis_name: str) -> float:
        """Retorna o valor do eixo do joystick entre -1 e 1."""
        if axis_name not in self.ctrl_map:
            self.DEBUGGER and print(f"Eixo '{axis_name}' não encontrado no mapa do controle.")
            return 0.0
        axis_index = self.ctrl_map[axis_name][1]
        return self.joystick.get_axis(axis_index)
