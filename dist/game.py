import pygame,sys,random
#Tạo Hàm

def draw_floor():
     screen.blit(floor,(floor_x_pos,630))
     screen.blit(floor,(floor_x_pos+703,630))
def create_pipe():
    random_pipe_pos = random.choice(pipe_height)
    bot_pipe = pipe_surface.get_rect(midtop = (800,random_pipe_pos))
    top_pipe = pipe_surface.get_rect(midtop = (800,random_pipe_pos-700))
    # Giảm kích thước của hình chữ nhật ống dưới và ống trên
    bot_pipe.inflate_ip(-10, -10)  # Giảm chiều rộng và chiều cao của bot_pipe
    top_pipe.inflate_ip(-10, -10)  # Giảm chiều rộng và chiều cao của top_pipe
    return bot_pipe, top_pipe
def move_pipe(pipes):
    for pipe in pipes:
        pipe.centerx -=5
    return pipes
def draw_pipe(pipes):
    for pipe in pipes:
        if pipe.bottom >= 600 :
            screen.blit(pipe_surface,pipe)
        else:
            flip_pipe = pygame.transform.flip(pipe_surface, False, True)#lật trục X: false, trục Y: True
            screen.blit(flip_pipe,pipe)
def check_collision(pipes):
    for pipe in pipes:
        if bird_rect.colliderect(pipe): #va chạm ống
            hit_sound.play()
            return False
    if bird_rect.top <= -75 or bird_rect.bottom >= 616: #va chạm sàn
        hit_sound.play()
        return False
    return True
def rotate_bird(bird1):
    new_bird = pygame.transform.rotozoom(bird1, -bird_movement*3,1)
    return new_bird
def bird_animation():
    new_bird = bird_list[bird_index]
    new_birdrect = new_bird.get_rect(center = (100, bird_rect.centery))
    return new_bird, new_birdrect
def score_display(game_state):
    if game_state == 'main game':
        score_surface = game_font.render(str(int(score)), True, (0,255,255))#Màu RGB, 255,255,255 là màu trắng
        score_rect = score_surface.get_rect(center = (350,100))
        screen.blit(score_surface, score_rect)
    if game_state == 'game over':
        score_surface = game_font.render(f'Score: {int(score)}', True, (0,255,255))#Màu RGB, 255,255,255 là màu trắng
        score_rect = score_surface.get_rect(center = (350,300))
        screen.blit(score_surface, score_rect)
        
        high_score_surface = game_font.render(f'High Score: {int(score)}', True, (0,255,255))#Màu RGB, 255,255,255 là màu trắng
        high_score_rect = high_score_surface.get_rect(center = (350,400))
        screen.blit(high_score_surface, high_score_rect)

        Continue_surface = game_font.render(f'Space to continue...', True, (0,255,255))#Màu RGB, 255,255,255 là màu trắng
        Continue_rect = score_surface.get_rect(center = (250,530))
        screen.blit(Continue_surface, Continue_rect)
def update_score(score, high_score):
    if score > high_score:
        high_score = score
    return high_score
def update_speed(score):
    global pipe_speed, floor_speed
    # Tăng tốc độ dựa trên điểm
    if score < 5:
        pipe_speed = 5
        floor_speed = 2
    elif score < 10:
        pipe_speed = 6
        floor_speed = 2
    elif score < 20:
        pipe_speed = 7
        floor_speed = 3
    else:
        pipe_speed = 8
        floor_speed = 4
pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
pygame.init()
screen = pygame.display.set_mode((729,768))
clock = pygame.time.Clock()
game_font = pygame.font.Font('04B_19.TTF',40)
#game_font_smaller = pygame.font.Font('04B_19.TTF',30)
#Tạo biến
gravity = 0.25
bird_movement = 0
pipe_speed = 5  # Tốc độ ban đầu của ống
floor_speed = 2  # Tốc độ ban đầu của sàn
game_active = True
score = 0
high_score = 0
#Chèn background
bg = pygame.image.load('assets/background-bird.png').convert() #Đổi PNG thành file nhẹ hơn
#bg = pygame.transform.scale2x(bg)   #phóng to backgound 2x
#Chèn sàn
floor = pygame.image.load('assets/result_floor1.png').convert_alpha()
floor_x_pos = 0 #Vị trí sàn
#Chèn màn hình game bắt đầu
# Thêm biến trạng thái 
start_screen_active = True  # Trạng thái màn hình bắt đầu

# Tải hình ảnh màn hình bắt đầu
start_screen = pygame.image.load('assets/gamestart-background.png').convert()  # Đặt tên file đúng
start_screen_rect = start_screen.get_rect(center=(363.5, 385))
#Tạo nhân vật
bird_up = pygame.transform.scale2x(pygame.image.load('assets/bluebird-upflap.png')).convert_alpha()
bird_mid = pygame.transform.scale2x(pygame.image.load('assets/bluebird-midflap.png')).convert_alpha()
bird_down = pygame.transform.scale2x(pygame.image.load('assets/bluebird-downflap.png')).convert_alpha()
bird_list = [bird_down, bird_mid, bird_up] #0, 1, 2
bird_index = 0
bird = bird_list[bird_index]
#bird = pygame.image.load('assets/yellowbird-midflap.png').convert_alpha()
#bird = pygame.transform.scale2x(bird) #phóng to chim 2x
bird_rect = bird.get_rect(center = (100,384))
bird_rect.inflate_ip(-40, -40)  # Giảm kích thước chiều rộng và chiều cao của hình chữ nhật
#Tạo timer cho bird
birdflap = pygame.USEREVENT + 1
pygame.time.set_timer(birdflap,200)
#Tạo ống
pipe_surface = pygame.image.load('assets/towervip1.png').convert_alpha()
pipe_surface = pygame.transform.scale2x(pipe_surface) #phóng to ống 2x
pipe_list = []
#Tạo timer
spawnpipe = pygame.USEREVENT
pipe_height = [250,300,350,400,450,500]
pygame.time.set_timer(spawnpipe,1500)

#Tạo màn hình kết thúc
game_over_surface = pygame.transform.scale2x(pygame.image.load('assets/gameover.png')).convert_alpha()
game_over_rect = game_over_surface.get_rect(center = (350,200))
#chèn âm thanh
flap_sound = pygame.mixer.Sound('sound/fly.mp3')
fly_sound=pygame.mixer.Sound('sound/sfx_swooshing.wav') 
fly_sound.set_volume(0.25)
hit_sound = pygame.mixer.Sound('sound/gameover.wav')
score_sound = pygame.mixer.Sound('sound/sfx_point.wav')
start_sound = pygame.mixer.Sound('sound/GameStart.mp3')
start_sound.set_volume(0.5)
in_game_sound = pygame.mixer.Sound('sound/InGame.mp3')
in_game_sound.set_volume(0.25)
game_over_sound = pygame.mixer.Sound('sound/GameEnd.mp3')  
game_over_sound.set_volume(0.5)
#score_sound_countdown = 100
#While loop game
while True:
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE: 
                if start_screen_active:  # Chuyển từ màn hình bắt đầu sang game
                    
                    start_screen_active = False
                    start_sound.stop()
                    game_active = True
                    in_game_sound.play()
                elif game_active:
                    bird_movement = 0
                    bird_movement =-8
                    flap_sound.play()
                    fly_sound.play()
                else:
                    game_active = True
                    game_over_sound.stop()
                    pipe_list.clear()
                    bird_rect.center = (100,384)
                    bird_movement = 0
                    score = 0
        if event.type == spawnpipe:
            pipe_list.extend(create_pipe())
            print(create_pipe)
        if event.type == birdflap:
            if bird_index < 2:
                bird_index +=1
            else:
                bird_index = 0
            bird, bird_rect = bird_animation()

    if start_screen_active:
        start_sound.play()
        screen.blit(start_screen,start_screen_rect)
    elif game_active:
       
        screen.blit(bg,(0,0))
        # chim
        bird_movement += gravity
        rotated_bird = rotate_bird(bird)
        bird_rect.centery += bird_movement
        screen.blit(rotated_bird,bird_rect)
        game_active = check_collision(pipe_list)
        #Ống
        pipe_list = move_pipe(pipe_list)
        draw_pipe(pipe_list)
        score_display('main game')
        update_speed(score)
         #Sàn
        floor_x_pos -=5
        draw_floor()
        if  floor_x_pos <= -3941:
            floor_x_pos=0
       
        for pipe in pipe_list:
            if pipe.centerx == bird_rect.centerx:  # Chỉ phát hiện khi chim vừa bay qua trung tâm ống
                score_sound.play()
                score += 0.5  # Tăng điểm ngay khi vượt qua pipe
    else:
        screen.blit(game_over_surface, game_over_rect)
        score_display('game over')
        high_score = update_score(score, high_score )
        in_game_sound.stop()
        game_over_sound.play()
        

    
   
    pygame.display.update()
    clock.tick(120)
