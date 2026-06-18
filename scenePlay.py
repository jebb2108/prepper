import pygame
import pygwidgets
import pyghelpers
import random
import time


from settings import *

class ScenePlay(pyghelpers.Scene):

    CORRECT_SOUND = None
    WRONG_SOUND = None

    def __init__(self, window):
        self.window = window
        self.bg_colors = list([MINT, ORANGE, BLUE, PURPLE])
        self.level = pygwidgets.DisplayText(window, (POS_ONE-10, WINDOW_HEIGHT//2-225), '', fontSize=64, textColor=BLACK)
        # Сообщение игроку, которое отражает состания ответов, выученных слов и т.д.
        self.introMessage = pygwidgets.DisplayText(window, (POS_ONE, WINDOW_HEIGHT//2-100), '', fontSize=50, textColor=RED)
        # Случайное слово, с котороым работает программа
        self.randomWord = pygwidgets.DisplayText(window, (WINDOW_WIDTH//2, WINDOW_HEIGHT//2), '', fontSize=50, textColor=BLACK)
        self.buttons = [
            pygwidgets.TextButton(window, (POS_ONE, WINDOW_HEIGHT - BOTTOM_LINE), '', width=24, height=24, fontSize=24, nickname=f'{POS_ONE}'),
                pygwidgets.TextButton(window, (POS_TWO, WINDOW_HEIGHT - BOTTOM_LINE), '', width=24, height=24, fontSize=24, nickname=f'{POS_TWO}'),
            pygwidgets.TextButton(window, (POS_THREE, WINDOW_HEIGHT - BOTTOM_LINE), '', width=24, height=24, fontSize=24, nickname=f'{POS_THREE}'),
            pygwidgets.TextButton(window, (POS_FOUR, WINDOW_HEIGHT - BOTTOM_LINE), '', width=24, height=24, fontSize=24, nickname=f'{POS_FOUR}'),
            pygwidgets.TextButton(window, (POS_FIVE, WINDOW_HEIGHT - BOTTOM_LINE), '', width=24, height=24, fontSize=24, nickname=f'{POS_FIVE}'),
            pygwidgets.TextButton(window, (POS_SIX, WINDOW_HEIGHT - BOTTOM_LINE), '', width=24, height=24, fontSize=24, nickname=f'{POS_SIX}'),
            pygwidgets.TextButton(window, (POS_SEVEN, WINDOW_HEIGHT - BOTTOM_LINE), '', width=24, height=24, fontSize=24, nickname=f'{POS_SEVEN}'),
        ]
        self.CORRECT_SOUND = pygame.mixer.Sound('sounds/correct.mp3')
        self.WRONG_SOUND = pygame.mixer.Sound('sounds/wrong.mp3')


    def getSceneKey(self):
        return SCENE_PLAY

    def enter(self, data):
        self.words = dict()
        self.labels = dict()
        for word in data:
            val = ''
            for ch in word:
                if ch.istitle():
                    val = ch
            key = word.replace(val, '*').replace('_', ' ')
            # 'сл*во': 'О'
            self.words[key] = val
        self.mistaken = {word: 1 for word in self.words}
        randKey, randVal = random.choice(list(self.words.items()))
        self.randomWord.setValue(randKey)
        self.randomWord.setLoc((POS_ONE if len(randVal) < 12 else
                                POS_ONE-len(randVal)*25, WINDOW_HEIGHT//2-50))
        self.randLabels(randVal)
        self.words.pop(randKey)
        self.targetVal = randVal

    def randLabels(self, val):
        locs = list([POS_ONE, POS_TWO, POS_THREE, POS_FOUR, POS_FIVE, POS_SIX, POS_SEVEN])
        chars = list(UPPER_CASE)
        similiar = list()
        random.shuffle(locs)
        random.shuffle(chars)
        for loc in locs:
            if len(chars) == len(UPPER_CASE):
                self.labels[loc] = val
                chars.remove(val)
                continue
            if not similiar and val:
                if val in 'ИЕОАЫЯ':
                    if val == 'И':
                        similiar.extend(['Е', 'Ы'])
                    elif val == 'Е':
                        similiar.extend(['И', 'Я', 'А', 'О'])
                    elif val == 'О':
                        similiar.extend(['А', 'Ы', 'Е'])
                    elif val == 'А':
                        similiar.extend(['О', 'Е'])
                    elif val == 'Ы':
                        similiar.extend(['О', 'А', 'Е', 'И'])
                    elif val == 'Я':
                        similiar.extend(['О', 'А', 'Е', 'И'])
                if similiar:
                    self.labels[loc] = similiar.pop()
                    val = ''
                    continue

            elif similiar:
                self.labels[loc] = similiar.pop()
                chars.remove(self.labels[loc])
            else:
                self.labels[loc] = chars.pop()

    def pickWord(self):
        if self.words:
            randKey, randVal = random.choice(list(self.words.items()))
            self.randomWord.setValue(randKey)
            self.randomWord.setLoc((POS_ONE if len(randVal) < 12 else
                                    POS_ONE-len(randVal)*25, WINDOW_HEIGHT//2-50))
            self.targetVal = randVal
            self.randLabels(self.targetVal)
            return
        self.introMessage.setValue('')
        self.randomWord.setValue('Слова закончились.\nВы молодец!')
        self.buttons.clear()
        self.level.setValue('')
        self.labels.clear()
        return


    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
            for button in self.buttons:
                if button.handleEvent(event):
                    self.checkWord(button.nickname)

                    # print('words:', self.words)
                    # print('mistaken:', self.mistaken)
                    # print('target:', self.targetVal)


    def checkWord(self, letter):
        if not self.randomWord.getValue() == 'Слова закончились.\nВы молодец!':
            if self.targetVal == self.labels[int(letter)]:
                if self.mistaken[self.randomWord.getValue()] == 0:
                    self.introMessage.setValue('Слово выучено!')
                    self.words.pop(self.randomWord.getValue())
                    self.pickWord()
                    self.CORRECT_SOUND.play()

                else:
                    self.introMessage.setValue('Правильно!')
                    self.mistaken[self.randomWord.getValue()] -= 1
                    self.pickWord()
                    self.CORRECT_SOUND.play()

            else:
                self.introMessage.setValue('Неправильно!')
                self.words[self.randomWord.getValue()] = self.targetVal
                self.mistaken[self.randomWord.getValue()] = 3
                self.WRONG_SOUND.play()

    def drawButtons(self):
        for button in self.buttons:
            button.draw()
        for label in self.labels:
            pygwidgets.DisplayText(self.window, (label+6, WINDOW_HEIGHT - BOTTOM_LINE+4),
                                   self.labels[label], fontSize=24, textColor=BLACK).draw()
    def checkLevel(self):
        if len(self.words) > 300:
            self.level.setValue('Уровень 1')
            return MINT
        elif 300 >= len(self.words) > 250:
            self.level.setValue('Уровень 2')
            return ORANGE
        elif 250 >= len(self.words) > 150:
            self.level.setValue('Уровень 3')
            return BLUE
        elif 150 >= len(self.words) > 0:
            self.level.setValue('Уровень 4')
            return PURPLE

        return MINT

    def draw(self):
        self.window.fill(self.checkLevel())
        self.level.draw()
        self.randomWord.draw()
        self.introMessage.draw()
        self.drawButtons()
        return

