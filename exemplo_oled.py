# exemplo_oled.py - Exemplo simples do display OLED da BitDogLab
#
# O display já vem ligado na placa: I2C1, SDA=GPIO14, SCL=GPIO15.
# Envie ssd1306.py para a placa e depois rode este arquivo.
import time
from machine import Pin, I2C
from ssd1306 import SSD1306_I2C

i2c = I2C(1, sda=Pin(14), scl=Pin(15), freq=400000)
print("Dispositivos I2C:", [hex(a) for a in i2c.scan()])   # deve mostrar 0x3c

oled = SSD1306_I2C(128, 64, i2c)

# 1) Tela de boas-vindas
oled.fill(0)                       # apaga tudo
oled.rect(0, 0, 128, 64, 1)        # moldura
oled.text("BitDogLab", 28, 8)
oled.text("OLED SSD1306", 16, 24)
oled.hline(10, 40, 108, 1)         # linha horizontal
oled.text("Ola, mundo!", 20, 48)
oled.show()                        # só aparece depois do show()
time.sleep(3)

# 2) Bolinha quicando + contador
x, y = 20, 20
vx, vy = 2, 1
RAIO = 4
contador = 0

while True:
    x += vx
    y += vy
    if x <= RAIO or x >= 127 - RAIO:
        vx = -vx
    if y <= 12 + RAIO or y >= 63 - RAIO:
        vy = -vy

    oled.fill(0)
    oled.text("Quadro: {}".format(contador), 0, 0)
    oled.hline(0, 10, 128, 1)
    oled.ellipse(x, y, RAIO, RAIO, 1, True)   # bolinha cheia
    oled.show()

    contador += 1
    time.sleep_ms(30)
