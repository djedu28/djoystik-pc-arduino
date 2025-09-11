import sys
import pygame


class XboxControllerReader:
    def __init__(self):
        pygame.init()
        pygame.joystick.init()
        self.joystick = None

        # Verifica se há algum controle conectado
        if pygame.joystick.get_count() > 0:
            self.joystick = pygame.joystick.Joystick(0)
            self.joystick.init()

            # Configurações dos joysticks
            self.left_deadzone = 0.19  # Zona morta esquerda
            self.right_deadzone = 0.19  # Zona morta direita
        else:
            print("Nenhum controle detectado!")
            sys.exit(1)

    def read_controller_state(self) -> dict:
        """Lê o estado atual do controle."""
        pygame.event.pump()

        state = {
            "left_stick_x": 0,
            "left_stick_y": 0,
            "right_stick_x": 0,
            "right_stick_y": 0,
            "triggers": 0,
            "buttons": 0,
        }

        # Leitura dos joysticks
        axis_count = self.joystick.get_numaxes()
        for i in range(axis_count):
            value = self.joystick.get_axis(i)

            # Mapeamento dos eixos principais
            if i == 0:  # Eixo X esquerdo
                if abs(value) > self.left_deadzone:
                    state["left_stick_x"] = value
            elif i == 1:  # Eixo Y esquerdo
                if abs(value) > self.left_deadzone:
                    state["left_stick_y"] = value
            elif i == 2:  # Gatilho esquerdo
                state["triggers"] = value
            elif i == 4:  # Eixo X direito
                if abs(value) > self.right_deadzone:
                    state["right_stick_x"] = value
            elif i == 3:  # Eixo Y direito
                if abs(value) > self.right_deadzone:
                    state["right_stick_y"] = value

        # Leitura dos botões
        button_count = self.joystick.get_numbuttons()
        for i in range(button_count):
            if self.joystick.get_button(i):
                state["buttons"] |= 1 << i

        return state
