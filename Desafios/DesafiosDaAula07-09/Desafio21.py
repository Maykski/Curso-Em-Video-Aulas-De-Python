# Desafio 21

from pydub import AudioSegment
from pydub.playback import play
song = AudioSegment.from_wav('Music1.wav')
play(song)

# todo - > apenas formato (.wav), tbm é nescessário importar o audio(sendo de arquivo .wav)

# Desafio 21 Corrigido 

import pygame

# todo - > pygame, usado para criar jogos com a linguagem python. as funcionalidade dessa biblioteca: Carregar:
#  .Imagens, Sounds, Videos e outros...
pygame.init()

# todo - > (pygame.init()) Regra numero 1 da biblioteca pygame, usado para ativar a biblioteca.
pygame.mixer.music.load('arquivocarregado.mp3')

# todo - > Funcionalidade para carregar o arquivo mp3 
pygame.mixer.music.play()
pygame.event.wait()