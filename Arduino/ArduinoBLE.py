# ArduinoBLE
import serial
import sys
from typing import List, Optional

class ArduinoBLE:
    def __init__(
        self, port: str = "", baud_rate: int = 115200, msg_end=r"\n",
        bypass_select: bool = False
    ):
        self.port = port
        self.baud_rate = baud_rate
        self.serial_connection: Optional[serial.Serial] = None
        self.msg_end = msg_end  # or r'\n' or r'\r\n' or r'\r' or ";" # Define o caractere de fim de mensagem

        if not bypass_select and port:
            self.connect()
        else:
            self.select_serial_port()
            self.connect()

    def connect(self, port: str = ""):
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
        if not data:
            return
        if self.serial_connection and self.serial_connection.is_open:
            try:
                self.serial_connection.write(f"{data}{self.msg_end}".encode())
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
        print("-" * 18)
        print("99: para atualizar")

        while True:
            try:
                choice = int(input("\nEscolha uma porta (número): "))
                if choice == 99:
                    print("Encerrando o programa.")
                    self.select_serial_port()
                    break
                if 0 <= choice < len(self.serial_ports):
                    self.port = self.serial_ports[choice]
                    break
                print("Opção inválida!")
            except ValueError:
                print("Por favor, digite um número válido!")
