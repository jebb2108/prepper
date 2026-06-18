import pygame
import pygwidgets
import pyghelpers
import random

import settings
from settings import *
from scenePlay import ScenePlay
from  sceneIntro import SceneIntro

pygame.init()
pygame.mixer.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

sceneIntro = SceneIntro(window)
scenePlay = ScenePlay(window)

scenes = [sceneIntro, scenePlay]
sceneMgr = pyghelpers.SceneMgr(scenes, FPS)
sceneMgr.run()

