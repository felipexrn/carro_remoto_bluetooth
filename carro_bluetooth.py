import serial
import serial.tools.list_ports
import pygame
import sys

# Encontra porta COM com descrição compatível
def encontrar_porta_bluetooth():
    portas = serial.tools.list_ports.comports()
    for porta in portas:
        if "Bluetooth" in porta.description or "HC" in porta.description or "Serial" in porta.description:
            return porta.device
    return None

# Tenta conectar
porta_com = encontrar_porta_bluetooth()

if porta_com is None:
    print("❌ Nenhum módulo Bluetooth detectado nas portas COM.")
    sys.exit()

try:
    serial_port = serial.Serial(porta_com, baudrate=9600, timeout=0.1)
    print(f"✅ Conectado ao módulo Bluetooth via {porta_com}")
except serial.SerialException:
    print(f"❌ Falha ao conectar à porta {porta_com}. Verifique o dispositivo.")
    sys.exit()

# Pygame
pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Taca-lhe pau Marquinhos!")

clock = pygame.time.Clock()

# Posição inicial do carro
x, y = 300, 300
velocidade = 5

# Loop principal
running = True
while running:
    screen.fill((30, 30, 30))

    # Desenha o fusca azul 
    pygame.draw.rect(screen, (0, 150, 255), (x - 10, y - 20, 20, 40))
    pygame.display.flip()

    # Se fechar janela sai
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Lê comando via Serial Bluetooth
    try:
        if serial_port.in_waiting > 0:
            data = serial_port.readline().decode("utf-8").strip().upper()
            if data:
                print(f"Comando recebido: {data}")
                if data == "UP":
                    y -= velocidade
                elif data == "DOWN":
                    y += velocidade
                elif data == "LEFT":
                    x -= velocidade
                elif data == "RIGHT":
                    x += velocidade
    except UnicodeDecodeError:
        pass  # Ignora erros de leitura mal formatada

    clock.tick(30)

# Acabou é tudo aqui
serial_port.close()
pygame.quit()
sys.exit()
