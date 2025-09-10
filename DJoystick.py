import pygame
import serial
import sys
from typing import List, Optional
import time


def map_range(x, in_min, in_max, out_min, out_max):
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


class ArduinoBLE:
    def __init__(self, port: str = "", baud_rate: int = 115200, bypass_select: bool = False):
        self.port = port
        self.baud_rate = baud_rate
        self.serial_connection: Optional[serial.Serial] = None

        if not bypass_select and port:
            self.connect()
        else:
            self.select_serial_port()
            self.connect()

    def connect(self,port: str = ""):
        if self.serial_connection and self.serial_connection.is_open:
            self.serial_connection.close()
        port = port if port else self.port
        try:
            self.serial_connection = serial.Serial(port, self.baud_rate, timeout=1)
            print(f"Conectado ao Arduino na porta {port} a {self.baud_rate} bps.")
        except serial.SerialException as e:
            print(f"Erro ao conectar na porta {port}: {e}")
            input("Pressione Enter para sair...")
            sys.exit(1)

    def send_data(self, data: str):
        if self.serial_connection and self.serial_connection.is_open:
            try:
                self.serial_connection.write(data.encode())
            except serial.SerialException as e:
                print(f"Erro ao enviar dados: {e}")
        else:
            print("Conexão serial não está aberta.")

    def disconnect(self):
        if self.serial_connection and self.serial_connection.is_open:
            self.serial_connection.close()
            print("Desconectado do Arduino.")

    def get_available_serial_ports(self) -> List[str]:
        """Lista todas as portas seriais disponíveis."""
        # Nota: No Linux, as portas são como '/dev/ttyUSB0'
        #       No Windows, são 'COM3', 'COM4', etc.
        import serial.tools.list_ports

        ports = [p.device for p in serial.tools.list_ports.comports()]
        return ports

    def select_serial_port(self):
        """Permite ao usuário selecionar uma porta serial."""
        self.serial_ports = self.get_available_serial_ports()

        if not self.serial_ports:
            print("Nenhuma porta serial encontrada!")
            sys.exit(1)

        print("\nPortas seriais disponíveis:")
        for i, port in enumerate(self.serial_ports):
            print(f"{i}: {port}")
        print("-"*18)
        print("99: para atualizar")

        while True:
            try:
                choice = int(input("\nEscolha uma porta (número): "))
                if (choice==99):
                    print("Encerrando o programa.")
                    self.select_serial_port()
                    break
                if 0 <= choice < len(self.serial_ports):
                    self.port = self.serial_ports[choice]
                    break
                print("Opção inválida!")
            except ValueError:
                print("Por favor, digite um número válido!")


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

            # Lista de portas seriais disponíveis
            self.serial_ports = []
            self.current_port = None
        else:
            print("Nenhum controle detectado!")
            sys.exit(1)

    def normalize_axis(self, value: float) -> int:
        return map_range(float(value), -1, 1, 0, 255)
        """Normaliza o valor do eixo para um valor entre 0 e 255."""
        # Converte o valor de -1 a 1 para 0 a 255
        # normalized = int((value + 1) * 127.5)
        # return max(0, min(255, normalized))

    def read_controller_state(self) -> dict:
        """Lê o estado atual do controle."""
        pygame.event.pump()

        state = {
            'left_stick_x': 0,
            'left_stick_y': 0,
            'right_stick_x': 0,
            'right_stick_y': 0,
            'triggers': 0,
            'buttons': 0
        }

        # Leitura dos joysticks
        axis_count = self.joystick.get_numaxes()
        for i in range(axis_count):
            value = self.joystick.get_axis(i)

            # Mapeamento dos eixos principais
            if i == 0:  # Eixo X esquerdo
                if abs(value) > self.left_deadzone:
                    state['left_stick_x'] = self.normalize_axis(value)
            elif i == 1:  # Eixo Y esquerdo
                if abs(value) > self.left_deadzone:
                    state['left_stick_y'] = self.normalize_axis(value)
            elif i == 2:  # Gatilho esquerdo
                state['triggers'] = self.normalize_axis(value)
            elif i == 4:  # Eixo X direito
                if abs(value) > self.right_deadzone:
                    state['right_stick_x'] = self.normalize_axis(value)
            elif i == 3:  # Eixo Y direito
                if abs(value) > self.right_deadzone:
                    state['right_stick_y'] = self.normalize_axis(value)

        # Leitura dos botões
        button_count = self.joystick.get_numbuttons()
        for i in range(button_count):
            if self.joystick.get_button(i):
                state['buttons'] |= (1 << i)

        return state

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
