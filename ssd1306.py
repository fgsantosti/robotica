# ssd1306.py - Driver do display OLED SSD1306 (I2C) para MicroPython
# Feito para a BitDogLab (Raspberry Pi Pico W / Pico 2 W), display 128x64.
#
# Mesma interface do driver do projeto game_rasp_mpu6050 (SSD1306_I2C,
# show(), contraste()) e também os nomes usados nos exemplos em inglês
# (contrast, invert, poweroff, poweron, rotate).
#
# Como é um FrameBuffer, já tem: fill, pixel, text, line, hline, vline,
# rect, ellipse, poly, scroll e blit.
import framebuf


class SSD1306_I2C(framebuf.FrameBuffer):
    def __init__(self, largura, altura, i2c, addr=0x3C):
        self.width = largura
        self.height = altura
        self.i2c = i2c
        self.addr = addr
        self.pages = altura // 8
        self.buffer = bytearray(self.pages * largura)
        super().__init__(self.buffer, largura, altura, framebuf.MONO_VLSB)
        self._iniciar()

    # ---------------- comunicação ----------------
    def _cmd(self, c):
        self.i2c.writeto(self.addr, bytes((0x80, c)))

    def _iniciar(self):
        for c in (
            0xAE,                    # display desligado
            0x20, 0x00,              # endereçamento horizontal
            0x40,                    # linha inicial 0
            0xA1,                    # espelha colunas
            0xA8, self.height - 1,   # multiplex
            0xC8,                    # varredura invertida
            0xD3, 0x00,              # offset
            0xDA, 0x12 if self.height == 64 else 0x02,
            0xD5, 0x80,              # clock
            0xD9, 0xF1,              # pré-carga
            0xDB, 0x30,              # VCOMH
            0x81, 0xFF,              # contraste
            0xA4,                    # segue a RAM
            0xA6,                    # modo normal (não invertido)
            0x8D, 0x14,              # charge pump ligado
            0xAF,                    # display ligado
        ):
            self._cmd(c)
        self.fill(0)
        self.show()

    # ---------------- comandos ----------------
    def show(self):
        """Envia o buffer para a tela (chame depois de desenhar)."""
        for c in (0x21, 0, self.width - 1, 0x22, 0, self.pages - 1):
            self._cmd(c)
        self.i2c.writevto(self.addr, (b"\x40", self.buffer))

    def contraste(self, valor):
        """Brilho de 0 a 255."""
        self._cmd(0x81)
        self._cmd(valor & 0xFF)

    def inverter(self, ligado):
        """True = fundo aceso e texto apagado."""
        self._cmd(0xA7 if ligado else 0xA6)

    def desligar(self):
        self._cmd(0xAE)

    def ligar(self):
        self._cmd(0xAF)

    def girar(self, girado):
        """True = imagem de cabeça para baixo (180°)."""
        self._cmd(0xA0 if girado else 0xA1)
        self._cmd(0xC0 if girado else 0xC8)

    # nomes em inglês, para usar exemplos da internet sem mudar nada
    contrast = contraste
    invert = inverter
    poweroff = desligar
    poweron = ligar
    rotate = girar
