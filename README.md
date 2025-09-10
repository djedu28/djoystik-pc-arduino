# D-Joystick
Um programa Python para ler o controle Xbox 360 e enviar os comandos para o Arduino através da porta serial. 

Vamos começar entendendo como funciona o sistema:

![diagrama](diagrama.png)

```mermaid
flowchart LR
    subgraph Entrada["Entrada"]
        Controller["Controle Xbox 360"]
    end
    
    subgraph Processamento["Processamento"]
        Read["Leitura de Estado"]
        Map["Mapeamento de Comandos"]
        Serial["Envio Serial"]
    end
    
    subgraph Saída["Saída"]
        Arduino["Arduino"]
    end
    
    Controller -->|"XInput"| Read
    Read -->|"Estado Raw"| Map
    Map -->|"Dados Mapeados"| Serial
    Serial -->|"UART"| Arduino
    
    style Entrada fill:#f9f,stroke:#333,color:#000
    style Processamento fill:#bbf,stroke:#333,color:#000
    style Saída fill:#bfb,stroke:#333,color:#000
```

O diagrama acima mostra o fluxo de dados do nosso sistema:

1. **Entrada**: O controle Xbox 360 se comunica com o PC através da API XInput
2. **Processamento**:
          - Leitura de Estado: Captura dos dados crus do controle (botões, joysticks, triggers)
  - Mapeamento de Comandos: Converte os dados crus em comandos que o Arduino entenderá
  - Envio Serial: Prepara e transmite os dados pela porta serial


3. **Saída**: O Arduino recebe os comandos através da comunicação UART (serial)

