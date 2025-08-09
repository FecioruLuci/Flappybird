import pygame
import sys
pygame.init()
WINDOW_WIDTH = 360
WINDOW_HEIGHT = 640
MAIN_CHAR_WIDTH = 40
MAIN_CHAR_HEIGHT = 40
MAIN_CHAR_SPEED = 25
culoare = (0, 0, 0)
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("FlappyBird")

class Imagine():
    def __init__(self, imagine, scale = None):
        img = pygame.image.load(imagine)
        if scale:
            img = pygame.transform.scale(img,scale)
        self.imagine = img

class MainChar():
    def __init__(self,x,y,gravity):
        self.imgchar = Imagine("W:/vscode/proiecte personale/flappyul.png", (MAIN_CHAR_WIDTH,MAIN_CHAR_HEIGHT))
        self.x = x
        self.y = y
        self.gravity = gravity
        self.velocityy = 15


        
        

background = Imagine("W:/vscode/proiecte personale/flappybackground.png")
bird = MainChar(150,WINDOW_HEIGHT/2,50)

def over():
    if bird.y <= 0 or bird.y >=WINDOW_HEIGHT:
        pygame.quit()
        sys.exit()
  

def draw():
    window.blit(background.imagine, (0,0))
    window.blit(bird.imgchar.imagine, (bird.x,bird.y))
    pygame.draw.rect(window,culoare,(10,0,50,225))
    pygame.draw.rect(window,culoare,((WINDOW_WIDTH-50)/2,0,50,100))
    pygame.draw.rect(window,culoare,(300,0,50,180))
    pygame.draw.rect(window,culoare,(10,(WINDOW_HEIGHT-225),50,250))
    pygame.draw.rect(window,culoare,((WINDOW_WIDTH-50)/2,(WINDOW_HEIGHT-325),50,WINDOW_HEIGHT-(WINDOW_HEIGHT-325)))
    pygame.draw.rect(window,culoare,(300,WINDOW_HEIGHT-180,50,180))
    pygame.display.flip()
run = True
while run:
    pygame.time.delay(60)
    bird.y += bird.velocityy
    bird.velocityy += 3

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird.velocityy = -15

    draw() 
    #over()



pygame.quit()
