import time
from Arduino.ArduinoBLE import ArduinoBLE
from Arduino.ardu_lib import map_range
from joystik_map.ControllerReader import ControllerReader

DEV_DISABLE_SERIAL = 0

"""
---- MENU ----
  w - frente
  s - tras
  a - esquerda
  d - direita
  q - girarEsquerda
  e - girarDireita
  f - PararMotores
  t - teste
  i - CarroBobo
  o - DEBUG
  m - MENU (HELP)
---- Mais ----
  u - Ping Ultrassonico 
  b - bozinar
  n - tocar musica
  C - Config. Bluetooth
  7 - modo_seguir linha
---------------
"""
dj_car_map = {
    #
    "A": "t", # teste
    "B": "e", # girarDireita
    "X": "q", # girarEsquerda
    "Y": "f",  # frear
    # pad
    "PAD_UP": "w",
    "PAD_D": "s",
    "PAD_L": "a",
    "PAD_R": "d",
    # esteiras
    "RB": "",
    "LB": "",
    "LEFT_STICK_BUTTON": "",
    "RIGHT_STICK_BUTTON": "",
    # comportamento
    "BACK": "i",  # modo CarroBobo
    "START": "l",  # ligar/desligar motor
    "RIGHT_STICK_PRESS": "b",  # buzina
    "LEFT_STICK_PRESS": "n",  # musica
}
class DJoystick:
    def __init__(self, port: str = "", baud_rate: int = 115200, bypass_select: bool = False):
        if (DEV_DISABLE_SERIAL):
            print("Serial desabilitada para desenvolvimento.")
        else:
            self.arduino = ArduinoBLE(port=port, baud_rate=baud_rate, msg_end="", bypass_select=bypass_select)
        self.controller = ControllerReader()

    def normalize_axis(self, value: float) -> int:
        """Normaliza o valor do eixo para um valor entre 0 e 255."""
        return map_range(float(value), -1, 1, 0, 255)
        # Converte o valor de -1 a 1 para 0 a 255
        # normalized = int((value + 1) * 127.5)
        # return max(0, min(255, normalized))

    def send_to_arduino(self, message: str):
        """Envia os dados para o Arduino."""
        self.arduino.send_data(message)

    def djcar_joy_map(self, state):
        """Mapeia o estado do joystick para comandos do DJCar."""
        if state is None:
            return None
        name = state[0]
        # esteiras COM LR
        if name in ["LEFT_TRIGGER", "LB"]:
            axis_value = (
                state[1]
                if name == "LEFT_TRIGGER"
                else self.controller.get_axis_value("LEFT_TRIGGER")
            )
            # Mapeia para 0-90 graus
            axis_value_map = map_range(axis_value, -1, 1, 0, 90)
            # direction = self.controller.get_axis_value(state[1])
            direction = 1 if self.controller.get_button_state("LB") else -1
            value = axis_value_map*direction
            print("name", name, value)
            return f"L:{value}"
        if name in ["RIGHT_TRIGGER", "RB"]:
            axis_value = (
                state[1]
                if name == "RIGHT_TRIGGER"
                else self.controller.get_axis_value("RIGHT_TRIGGER")
            )
            # Mapeia para 0-90 graus
            axis_value_map = map_range(axis_value, -1, 1, 0, 90)
            # direction = self.controller.get_axis_value(state[1])
            direction = 1 if self.controller.get_button_state("RB") else -1
            value = axis_value_map * direction
            print("name", name, value)
            return f"R:{value}"
        elif name in dj_car_map.keys():
            return dj_car_map[name] # Retorna a primeira letra do nome do botão
        # return "p"

    def loop(self):

        print("\nPressione Ctrl+C para encerrar")
        try:
            while True:
                state = self.controller.get_joy_key_pressed()
                if state is None:
                    continue
                # Exibe os dados no console
                msg = self.djcar_joy_map(state)

                if msg is None:
                    continue

                print(f"Enviando para o Arduino: {msg}")

                # Envia para o Arduino
                if not (DEV_DISABLE_SERIAL):
                    self.send_to_arduino(msg)

                # Delay para não sobrecarregar a serial
                time.sleep(0.05)

        except KeyboardInterrupt:
            print("\nPrograma encerrado!")
            self.arduino.disconnect()

def main():
    dj_joystick = DJoystick(bypass_select=True)
    dj_joystick.loop()


if __name__ == "__main__":
    main()
