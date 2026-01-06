import pygame, sys, time, random
pygame.init()
screen = pygame.display.set_mode((1280, 1024))
#pygame.mixer.init()
#pygame.mixer.music.load("C:\\Users\\KiKi\\OneDrive\\Desktop\\Playlists\\Emerald Realm.mp3")
#pygame.mixer.music.play(-1)
dif = 25
x1 = 720
y1 = 480
check_errors = pygame.init()
if check_errors[1] > 0:
    print(f'[!] Had {check_errors[1]} game lỗi rùi, bái bai =))')
    sys.exit(-1)
else:
    print('[+] sửa game thành công, bắt đầu chơi hoiii ạa >v<!!!')
pygame.display.set_caption('rắn lokya')
game_window = pygame.display.set_mode((x1, y1))
black = pygame.Color(0, 0, 0)
white = pygame.Color(255, 255, 255)
red   = pygame.Color(255, 0, 0)
pink  = pygame.Color(255, 105, 180)   # màu hồng
fps1 = pygame.time.Clock()
a1 = [100, 50] 
meoww = [[100, 50], [90, 50], [80, 50]] 
a2 = [random.randrange(1, (x1//10)) * 10,
      random.randrange(1, (y1//10)) * 10]
KiKi = True
vt = 'RIGHT'
change_to = vt
diem = 0
def game_over():
    my_font = pygame.font.SysFont('Consolas', 90)
    game_over_surface = my_font.render('YOU DIED :))', True, red)
    game_over_rect = game_over_surface.get_rect()
    game_over_rect.midtop = (x1/2, y1/4)
    game_window.fill(black)
    game_window.blit(game_over_surface, game_over_rect)
    show_score(0, red, 'times', 20)
    pygame.display.flip()
    pygame.mixer.music.stop()
    pygame.time.wait(3000)
    pygame.quit()
def show_score(choice, color, font, size):
    score_font = pygame.font.SysFont(font, size)
    score_surface = score_font.render('====> ' + str(diem), True, color)
    score_rect = score_surface.get_rect()
    if choice == 1:
        score_rect.midtop = (x1/10, 15)
    else:
        score_rect.midtop = (x1/2, y1/1.25)
    game_window.blit(score_surface, score_rect)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == ord('w'):
                change_to = 'UP'
            if event.key == pygame.K_DOWN or event.key == ord('s'):
                change_to = 'DOWN'
            if event.key == pygame.K_LEFT or event.key == ord('a'):
                change_to = 'LEFT'
            if event.key == pygame.K_RIGHT or event.key == ord('d'):
                change_to = 'RIGHT'
            if event.key == pygame.K_ESCAPE:
                pygame.event.post(pygame.event.Event(pygame.QUIT))
    if change_to == 'UP' and vt != 'DOWN':
        vt = 'UP'
    if change_to == 'DOWN' and vt != 'UP':
        vt = 'DOWN'
    if change_to == 'LEFT' and vt != 'RIGHT':
        vt = 'LEFT'
    if change_to == 'RIGHT' and vt != 'LEFT':
        vt = 'RIGHT'
    if vt == 'UP':
        a1[1] -= 10
    if vt == 'DOWN':
        a1[1] += 10
    if vt == 'LEFT':
        a1[0] -= 10
    if vt == 'RIGHT':
        a1[0] += 10
    meoww.insert(0, list(a1))
    if a1[0] == a2[0] and a1[1] == a2[1]:
        diem += 8 # = điểm trong điện thoại nokia của bà ngoại tớ =)))
        KiKi = False
    else:
        meoww.pop()
    if not KiKi:
        a2 = [random.randrange(1, (x1//10)) * 10,
              random.randrange(1, (y1//10)) * 10]
    KiKi = True
    game_window.fill(black)
    for i, pos in enumerate(meoww):
        if i == 0:
            pygame.draw.circle(game_window, pink, (pos[0]+5, pos[1]+5), 8)
            pygame.draw.circle(game_window, black, (pos[0]+3, pos[1]+3), 2)
            pygame.draw.circle(game_window, black, (pos[0]+8, pos[1]+3), 2)
            pygame.draw.arc(game_window, black, (pos[0]+2, pos[1]+5, 8, 5), 3.14, 2*3.14, 2)
        else: 
            pygame.draw.rect(game_window, pink, pygame.Rect(pos[0], pos[1], 10, 10))
    pygame.draw.circle(game_window, red, (a2[0]+5, a2[1]+5), 5)
    if a1[0] < 0 or a1[0] > x1-10:
        game_over()
    if a1[1] < 0 or a1[1] > y1-10:
        game_over()
    for block in meoww[1:]:
        if a1[0] == block[0] and a1[1] == block[1]:
            game_over()
    show_score(1, white, 'consolas', 20)
    pygame.display.update()
    fps1.tick(dif)
    # nam béo
    #pygame.quit()
#    window
    #window.mainLoop()
    #include <iostream>
    #using namespace std;
    #int main() {
    #    cout << "Hello, World! :))" << endl;
    #    return 0;
    #}v