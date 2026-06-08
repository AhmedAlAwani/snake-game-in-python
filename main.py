import pygame,sys,random
from pygame.math import Vector2


class MAIN:
    def __init__(self):
        self.snake = SNAKE()
        self.fruit = FRUIT()

    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()


    def draw_elements(self):
        self.draw_grass()
        self.draw_score()
        self.snake.draw_snake()
        self.fruit.draw_fruit()


    def check_collision(self):
        if self.fruit.pos == self.snake.body[0]:
            self.fruit.randomize()
            self.snake.add_block()
            self.snake.play_crunch_sound()

        for block in self.snake.body[1:]:
            if block == self.fruit.pos:
                self.fruit.randomize()

    def check_fail(self):
        if not(0 <= self.snake.body[0].x < cell_number and 0 <= self.snake.body[0].y < cell_number ):
            self.game_over()

        for block in self.snake.body[1:]:
            if block == self.snake.body[0]:
                self.game_over()

    def game_over(self):
        self.snake.reset()

    @staticmethod
    def draw_grass():
        grass_color=(150,215,150)
        for row in range(cell_number):
            if row %2==0:
                for col in range(cell_number):
                    if col % 2 == 0:
                        grass_rect = pygame.Rect(cell_size * col, row*cell_size, cell_size, cell_size)
                        pygame.draw.rect(screen, grass_color, grass_rect)
            else:
                for col in range(cell_number):
                    if col % 2 != 0:
                        grass_rect = pygame.Rect(cell_size * col, row*cell_size, cell_size, cell_size)
                        pygame.draw.rect(screen, grass_color, grass_rect)

    def draw_score(self):
        score_text=str(len(self.snake.body)-3)
        score_surface=game_font.render(score_text,True,(56,74,12))
        score_x=int(cell_size*cell_number-60)
        score_y = int(cell_size * cell_number - 40)
        score_rect = score_surface.get_rect(center=(score_x, score_y))
        screen.blit(score_surface,score_rect)
        ananas.get_rect(midright=(score_rect.left, score_rect.centery))

        fruit_score_pos=ananas.get_rect(midright=(score_rect.left,score_rect.centery))
        screen.blit(ananas,fruit_score_pos)

class SNAKE:
    def __init__(self):
        self.tail = None
        self.head = None
        self.body =[Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.direction=Vector2(0,0)
        self.new_block=False

        def load_sprite(path):
            image = pygame.image.load(path).convert_alpha()
            return pygame.transform.smoothscale(image, (cell_size, cell_size))

        self.head_up = load_sprite('Graphics/head_up.png')
        self.head_down = load_sprite('Graphics/head_down.png')
        self.head_right = load_sprite('Graphics/head_right.png')
        self.head_left = load_sprite('Graphics/head_left.png')

        self.tail_up = load_sprite('Graphics/tail_up.png')
        self.tail_down = load_sprite('Graphics/tail_down.png')
        self.tail_right = load_sprite('Graphics/tail_right.png')
        self.tail_left = load_sprite('Graphics/tail_left.png')

        self.body_vertical = load_sprite('Graphics/body_vertical.png')
        self.body_horizontal = load_sprite('Graphics/body_horizontal.png')

        self.body_tr = load_sprite('Graphics/body_tr.png')
        self.body_tl = load_sprite('Graphics/body_tl.png')
        self.body_br = load_sprite('Graphics/body_br.png')
        self.body_bl = load_sprite('Graphics/body_bl.png')

        self.crunch_sound = pygame.mixer.Sound("Sounds/crunch.wav")

    def draw_snake(self):
        self.update_head_graphics()
        self.update_tail_graphics()

        for index,block in enumerate(self.body):

            x_pos = int(block.x * cell_size)
            y_pos = int(block.y * cell_size)
            block_rect = pygame.Rect(x_pos,y_pos,cell_size,cell_size)

            if index == 0:
                screen.blit(self.head,block_rect)
            elif index == len(self.body)-1:
                screen.blit(self.tail,block_rect)
            else:
                pb = self.body[index + 1] - block
                nb = self.body[index - 1] - block

                if pb.x == nb.x:
                    screen.blit(self.body_vertical, block_rect)
                elif pb.y == nb.y:
                    screen.blit(self.body_horizontal, block_rect)
                else:
                    corner = pb + nb
                    if corner == Vector2(1, 1):
                        screen.blit(self.body_tl, block_rect)
                    elif corner == Vector2(1, -1):
                        screen.blit(self.body_bl, block_rect)
                    elif corner == Vector2(-1, 1):
                        screen.blit(self.body_tr, block_rect)
                    elif corner == Vector2(-1, -1):
                        screen.blit(self.body_br, block_rect)

    def update_head_graphics(self):
        hr=self.body[1]-self.body[0]
        if hr == Vector2(1,0): self.head=self.head_left
        elif hr == Vector2(-1,0): self.head=self.head_right
        elif hr == Vector2(0,1): self.head=self.head_up
        elif hr == Vector2(0,-1): self.head=self.head_down

    def update_tail_graphics(self):
        tr=self.body[-1]-self.body[-2]
        if tr == Vector2(1,0): self.tail=self.tail_right
        elif tr == Vector2(-1,0): self.tail=self.tail_left
        elif tr == Vector2(0,1): self.tail=self.tail_down
        elif tr == Vector2(0,-1): self.tail=self.tail_up


    def move_snake(self):
        if self.new_block:
            body_copy = self.body[:]
        else:
            body_copy=self.body[:-1]
        body_copy.insert(0,body_copy[0]+ self.direction)
        self.body=body_copy[:]
        self.new_block=False

    def add_block(self):
        self.new_block=True

    def play_crunch_sound(self):
        self.crunch_sound.play()

    def reset(self):
        self.body =[Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.direction = Vector2(0, 0)

class FRUIT:
    def __init__(self):
        self.x = random.randint(0, cell_number - 1)
        self.y = random.randint(0, cell_number - 1)
        self.pos = Vector2(self.x, self.y)
        self.randomize()

    def randomize(self):
        self.x=random.randint(0,cell_number-1)
        self.y=random.randint(0,cell_number-1)
        self.pos = Vector2(self.x,self.y)

    def draw_fruit(self):
        fruit_rect = pygame.Rect(int(self.pos.x*cell_size),int(self.pos.y*cell_size),cell_size,cell_size)
        screen.blit(ananas,fruit_rect)
        # pygame.draw.rect(screen,(120,160,114),fruit_rect)


pygame.mixer.pre_init(44100,-16,2,512)
pygame.init()

cell_size=30
cell_number=15

screen = pygame.display.set_mode((cell_number*cell_size, cell_number*cell_size))
clock = pygame.time.Clock()
ananas = pygame.image.load('Graphics/ananas.png').convert_alpha()
ananas = pygame.transform.scale(ananas, (cell_size, cell_size))
game_font= pygame.font.Font('Font/Gokart Bubble.otf',25)

main_game = MAIN()

SCREEN_UPDATE=pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE,150)

while True:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == SCREEN_UPDATE:
            main_game.update()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                if main_game.snake.direction.y != 1:
                    main_game.snake.direction =Vector2(0,-1)
            if event.key == pygame.K_DOWN:
                if main_game.snake.direction.y != -1:
                    main_game.snake.direction =Vector2(0,1)
            if event.key == pygame.K_RIGHT:
                if main_game.snake.direction.x != -1:
                    main_game.snake.direction =Vector2(1,0)
            if event.key == pygame.K_LEFT:
                if main_game.snake.direction.x != 1:
                    main_game.snake.direction =Vector2(-1,0)


    screen.fill((100,215,100))
    main_game.draw_elements()
    pygame.display.update()
    clock.tick(60)
