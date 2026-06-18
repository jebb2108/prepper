import pygame
import pygwidgets
import pyghelpers
from settings import *

class SceneIntro(pyghelpers.Scene):
    def __init__(self, window):
        self.window = window
        self.message = pygwidgets.DisplayText(self.window, (POS_ONE-25, WINDOW_HEIGHT//2-75), 'Нажмите "Q", чтобы выйти из игры', fontSize=28, textColor=BLACK)
        self.playButton = pygwidgets.TextButton(self.window, (WINDOW_WIDTH//2-50, WINDOW_HEIGHT//2-25), 'Играть', width=100, height=50, fontSize=24)
        f = open('words.txt', 'r')
        self.data = set([word.removesuffix('\n') if word.endswith('\n') else word for word in f.readlines()])

    def getSceneKey(self):
        return SCENE_INTRO

    def enter(self, data):
        pass
    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.playButton.STATE_ARMED:
                    self.goToScene(SCENE_PLAY, self.data)

    def draw(self):
        self.window.fill(MINT)
        self.playButton.draw()
        self.message.draw()

    def leave(self):
        pass

