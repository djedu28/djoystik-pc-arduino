import pygame
pygame.init()
pygame.joystick.init()

joystick = pygame.joystick.Joystick(0)

print(f"Joystick '{joystick.get_name()}' inicializado.")


print(f"Controller Name: {controller.get_name()}")
print(f"Number of Axes: {controller.get_numaxes()}")
print(f"Number of Buttons: {controller.get_numbuttons()}")
print(f"Number of Hats: {controller.get_numhats()}")

    
# Loop para ler e exibir os estados dos eixos
running = True
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
	# Pega o estado atual dos eixos
	# Cada eixo é um valor entre -1.0 e 1.0
	for i in range(joystick.get_numaxes()):
		axis_value = joystick.get_axis(i)
		print(f"Eixo {i}: {axis_value:.3f}", end="\t")
	print()
	pygame.time.wait(100) # Espera 100 milissegundos para evitar sobrecarregar o sistema