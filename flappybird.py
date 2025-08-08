import pygame
pygame.init()
WINDOW_WIDTH = 360
WINDOW_HEIGHT = 640
MAIN_CHAR_WIDTH = 40
MAIN_CHAR_HEIGHT = 40
MAIN_CHAR_SPEED = 25
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("FlappyBird")

class Imagine():
    def __init__(self, imagine, scale = None):
        img = pygame.image.load(imagine)
        if scale:
            img = pygame.transform.scale(img,scale)
        self.imagine = img

class MainChar():
    def __init__(self,gravity,x,y):
        self.imgchar = Imagine("W:/vscode/proiecte personale/flappyul.png", (MAIN_CHAR_WIDTH,MAIN_CHAR_HEIGHT))
        self.x = x
        self.y = y
        self.gravity = gravity


        
        

background = Imagine("W:/vscode/proiecte personale/flappybackground.png")
bird = MainChar(0,50,WINDOW_HEIGHT/2)


def draw():
    window.blit(background.imagine, (0,0))
    window.blit(bird.imgchar.imagine, (bird.x,bird.y))
    pygame.display.flip()

run = True
while run:
    pygame.time.delay(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird.y -= MAIN_CHAR_SPEED

    draw()



pygame.quit()