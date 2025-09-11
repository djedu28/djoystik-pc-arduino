import pygame
import serial
import time
from Arduino.ArduinoBLE import ArduinoBLE
from Arduino.ardu_lib import map_range


class DJoystick:
    def __init__(self, port: str = "", baud_rate: int = 115200, bypass_select: bool = False):
        self.arduino = ArduinoBLE(port, baud_rate, bypass_select)
        self.controller = XboxControllerReader()

    def send_to_arduino(self, data: dict):
        """Envia os dados para o Arduino."""

        # Formato da mensagem: LXLX,LYLX,RXRX,RYRX,T,B
        message = f"{data['left_stick_x']},{data['left_stick_y']},"
        message += f"{data['right_stick_x']},{data['right_stick_y']},"
        message += f"{data['triggers']},{data['buttons']}\n"

        try:
            self.arduino.send_data(message)
        except serial.SerialException as e:
            print(f"Erro na comunicação serial: {e}")

    def loop(self):

        print("\nPressione Ctrl+C para encerrar")
        try:
            while True:
                state = self.controller.read_controller_state()

                # Exibe os dados no console
                print(f"\rLX: {state['left_stick_x']} LY: {state['left_stick_y']} "
                    f"RX: {state['right_stick_x']} RY: {state['right_stick_y']} "
                    f"T: {state['triggers']} B: {state['buttons']:016b}", 
                    " "*5,  # Espaço extra para limpar o final da linha
                end='\r')

                # Envia para o Arduino
                self.send_to_arduino(state)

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
