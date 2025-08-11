import pygame
import sys
import time
pygame.init()
WINDOW_WIDTH = 360
WINDOW_HEIGHT = 640
MAIN_CHAR_WIDTH = 40
MAIN_CHAR_HEIGHT = 40
MAIN_CHAR_SPEED = 25
WALL_SPEED = 5
B_WIDTH = 20
B_HEIGHT = 20
culoare = (0, 0, 0)
score_culoare = (250, 65, 191)
buton_culoare = (197, 82, 255)
buton_culoarebcg = (82, 113, 255)
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("FlappyBird")
immunity = pygame.USEREVENT + 1
is_immune = True
game_over = False
score = 0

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

  
class Buton():
    def __init__(self,x,y,bwidth,bheight,culoareaa,culoareaabck,text):
        self.x = x
        self.y = y
        self.culoareaa = culoareaa
        self.culoareaabck = culoareaabck
        self.text = text
        self.bwitdth = bwidth
        self.bheight = bheight

    def draw(self,window):
        pygame.draw.rect(window,self.culoareaa,(self.x,self.y,self.bwitdth,self.bheight))
        font = pygame.font.Font(None,32)
        textu = font.render(self.text,True,self.culoareaa,self.culoareaabck)
        text_rect = textu.get_rect(center=(self.x + self.bwitdth / 2, self.y + self.bheight / 2))
        window.blit(textu,text_rect)


butonul = Buton((WINDOW_WIDTH-B_WIDTH)/2,(WINDOW_HEIGHT-B_HEIGHT)/2,B_WIDTH,B_HEIGHT,buton_culoare,buton_culoarebcg,"Restart")
background = Imagine("W:/vscode/proiecte personale/flappybackground.png")
bird = MainChar(150,WINDOW_HEIGHT/2,50)
  
walls = [
    pygame.Rect((10,0,50,225)),
    pygame.Rect(((WINDOW_WIDTH-50)/2,0,50,100)),
    pygame.Rect((300,0,50,180)),
    pygame.Rect((10,(WINDOW_HEIGHT-225),50,250)),
    pygame.Rect(((WINDOW_WIDTH-50)/2,(WINDOW_HEIGHT-325),50,WINDOW_HEIGHT-(WINDOW_HEIGHT-325))),
    pygame.Rect((300,WINDOW_HEIGHT-180,50,180))
]

def draw():
    window.blit(background.imagine, (0,0))
    window.blit(bird.imgchar.imagine, (bird.x,bird.y))
    font = pygame.font.Font(None, 32)
    text = font.render(f"Score: {score:.0f}",False,score_culoare)
    window.blit(text,((WINDOW_WIDTH-50)/2,10))
    for wall in walls: 
        pygame.draw.rect(window,culoare,wall)
    
    if game_over:
        butonul.draw(window)

    pygame.display.flip()
run = True   
while run:
    pygame.time.delay(60)
    if not game_over:
        bird.y += bird.velocityy
        bird.velocityy += 3
        for wall in walls:
            wall.x -= WALL_SPEED
            if wall.x + wall.width == 0:
                wall.x = WINDOW_WIDTH
                score += 1/2
            bird_rect = pygame.Rect(bird.x,bird.y,MAIN_CHAR_WIDTH,MAIN_CHAR_HEIGHT)
            collide = wall.colliderect(bird_rect)
            if collide and is_immune:
                pygame.time.set_timer(immunity,1000)
            if collide and not is_immune:
                game_over = True
                butonul.draw(window)
                pygame.display.flip()
            if bird.y <= 0 or bird.y + MAIN_CHAR_HEIGHT >=WINDOW_HEIGHT:
                game_over = True
                butonul.draw(window)


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if game_over:
            bird.velocityy = 0
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx,my = pygame.mouse.get_pos()
                buton_rect = pygame.Rect(butonul.x,butonul.y,butonul.bwitdth,butonul.bheight)
                if buton_rect.collidepoint(mx,my):
                    bird.y = WINDOW_HEIGHT / 2
                    game_over = False
                    is_immune = True
                    if collide and is_immune:
                        pygame.time.set_timer(immunity,1000)
                    bird.y += bird.velocityy
                    bird.velocityy += 3
                    bird.x = 150
                    walls[0].x,walls[0].y = 10,0
                    walls[1].x,walls[1].y = (WINDOW_WIDTH-50)/2,0
                    walls[2].x,walls[2].y = 300,0
                    walls[3].x,walls[3].y = 10,(WINDOW_HEIGHT-225)
                    walls[4].x,walls[4].y = (WINDOW_WIDTH-50)/2,(WINDOW_HEIGHT-325)
                    walls[5].x,walls[5].y = 300,WINDOW_HEIGHT-180
                    score = 0


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird.velocityy = -20
        
        if event.type == immunity:
            is_immune = False
            pygame.time.set_timer(immunity,0)

    draw() 

pygame.quit() 
