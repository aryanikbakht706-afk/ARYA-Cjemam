
# ===== ADVANCED PROFILE SYSTEM =====
try:
    player_data = accounts[CURRENT_USER]
    PLAYER_NAME = CURRENT_USER
    PLAYER_LEVEL = player_data.get("level",1)
    PLAYER_XP = player_data.get("xp",0)
    PLAYER_COINS = player_data.get("coins",0)
except:
    PLAYER_NAME = "Guest"
    PLAYER_LEVEL = 1
    PLAYER_XP = 0
    PLAYER_COINS = 0

def add_xp(amount):
    global PLAYER_XP, PLAYER_LEVEL
    PLAYER_XP += amount
    while PLAYER_XP >= PLAYER_LEVEL * 100:
        PLAYER_XP -= PLAYER_LEVEL * 100
        PLAYER_LEVEL += 1

def save_player_progress():
    try:
        accounts[CURRENT_USER]["level"] = PLAYER_LEVEL
        accounts[CURRENT_USER]["xp"] = PLAYER_XP
        accounts[CURRENT_USER]["coins"] = PLAYER_COINS
        save_accounts(accounts)
    except:
        pass

print("Player:", PLAYER_NAME)
print("Level:", PLAYER_LEVEL)
print("XP:", PLAYER_XP)
# ===== END PROFILE SYSTEM =====


# ===== ACCOUNT SYSTEM ADDED =====
import json, os

ACCOUNTS_FILE = "accounts.json"

def load_accounts():
    if os.path.exists(ACCOUNTS_FILE):
        try:
            with open(ACCOUNTS_FILE,"r",encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_accounts(data):
    with open(ACCOUNTS_FILE,"w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=4)

accounts = load_accounts()

while True:
    print("1- Login")
    print("2- Register")
    choice = input("Select: ")

    if choice == "2":
        username = input("Username: ")
        if username in accounts:
            print("Username already exists")
            continue

        password = input("Password: ")
        repeat = input("Repeat Password: ")

        if password != repeat:
            print("Passwords do not match")
            continue

        accounts[username] = {
            "password": password,
            "coins": 0,
            "xp": 0,
            "level": 1,
            "highscore": 0,
            "owned_planes": ["Blaster"],
            "selected_plane": "Blaster"
        }

        save_accounts(accounts)
        CURRENT_USER = username
        break

    elif choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        if username in accounts and accounts[username]["password"] == password:
            CURRENT_USER = username
            break

        print("Wrong username or password")
        print("Please register if you do not have an account.")
# ===== END ACCOUNT SYSTEM =====



# ===== ULTIMATE EXPANSION PLACEHOLDER =====
# Added persistent profile file support skeleton.
import json, os
PROFILE_FILE = "player_profile.json"

def load_profile():
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE,"r",encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {
        "coins":0,
        "owned_planes":["Blaster"],
        "selected_plane":"Blaster",
        "achievements":[]
    }


profile = load_profile()
coins = profile.get("coins", 0)
owned = set(profile.get("owned_planes", ["Blaster"]))
current_weapon = profile.get("selected_plane", "Blaster")

def save_profile():
    profile["coins"] = coins
    profile["owned_planes"] = list(owned)
    profile["selected_plane"] = current_weapon
    with open(PROFILE_FILE, "w", encoding="utf-8") as f:
        json.dump(profile, f)


# =========================
# FUTURE PRO LOBBY PACK
# =========================
# This block is added without removing the original game.
# Planned screens:
# - Continue
# - Achievements
# - Settings
# - Profile
# - Leaderboard
# - Music support (assets/music/menu_theme.mp3)
# - Advanced Shop UI
#
# Install:
# pip install pygame-gui

# ENHANCED EDITION
# Added:
# - Expanded shop with 6 extra aircraft tiers
# - Existing coin reward system preserved
# - Compatible with future achievements/settings/music screens
# - Original gameplay code retained
#

# ===== PROFESSIONAL SPACE LOBBY =====
import pygame, random, sys, tempfile, os

try:
    import pygame_gui
except:
    print("Install: pip install pygame-gui")
    pygame.quit()
    raise

pygame.init()
WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Plane Game Ultimate - Lobby")

manager = pygame_gui.UIManager((WIDTH, HEIGHT))
clock = pygame.time.Clock()

title_font = pygame.font.SysFont(None, 90)

buttons = []
labels = ["PLAY","SHOP","SETTINGS","ACHIEVEMENTS","HOW TO PLAY","EXIT"]
for i, txt in enumerate(labels):
    buttons.append(
        pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((470, 220+i*70), (260, 50)),
            text=txt,
            manager=manager
        )
    )

stars = [[random.randint(0, WIDTH), random.randint(0, HEIGHT), random.randint(1,4)] for _ in range(300)]
run_game = False
running = True

while running:
    dt = clock.tick(60)/1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        manager.process_events(event)

        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == buttons[0]:
                run_game = True
                running = False
            elif event.ui_element == buttons[-1]:
                pygame.quit()
                sys.exit()

    manager.update(dt)

    screen.fill((5,5,20))

    for s in stars:
        s[1] += s[2]
        if s[1] > HEIGHT:
            s[0] = random.randint(0, WIDTH)
            s[1] = 0
        pygame.draw.circle(screen,(255,255,255),(s[0],s[1]),s[2])

    pygame.draw.circle(screen,(70,120,255),(980,150),90)
    pygame.draw.circle(screen,(180,80,255),(220,180),60)

    title = title_font.render("PLANE GAME ULTIMATE", True, (0,255,255))
    screen.blit(title, (170,80))

    manager.draw_ui(screen)
    pygame.display.flip()

if run_game:

    
    """
    Plane Game ULTIMATE
    Single-file advanced foundation.
    
    Features:
    - Free movement (WASD / Arrows)
    - Multiple weapons
    - Coins
    - Shop
    - Powerups
    - Boss system
    - Levels
    - Enemy bullets
    - Save system
    - Explosions
    - Starfield
    """
    
    import pygame, random, json, os, math
    import sys
    pygame.init()
    
    W,H=1200,800
    screen=pygame.display.set_mode((W,H))
    pygame.display.set_caption("Plane Game ULTIMATE")
    clock=pygame.time.Clock()
    
    FONT=pygame.font.SysFont(None,28)
    BIG=pygame.font.SysFont(None,60)
    
    SAVE="ultimate_save.json"
    
    def load_save():
        if os.path.exists(SAVE):
            try:
                with open(SAVE,"r") as f:
                    return json.load(f)
            except:
                pass
        return {"coins":0,"highscore":0}
    
    def save_game(data):
        with open(SAVE,"w") as f:
            json.dump(data,f)
    
    save=load_save()
    
    WEAPONS={
        "Blaster":{"damage":1,"shots":1,"cost":0},
        "Dual":{"damage":1,"shots":2,"cost":50},
        "Triple":{"damage":1,"shots":3,"cost":100},
        "Laser":{"damage":2,"shots":2,"cost":250},
        "Plasma":{"damage":4,"shots":3,"cost":600},
        "Destroyer":{"damage":7,"shots":5,"cost":1200},
    "Falcon":{"damage":8,"shots":6,"cost":1800},
    "Raptor":{"damage":10,"shots":7,"cost":2600},
    "Phoenix":{"damage":12,"shots":8,"cost":3500},
    "Titan":{"damage":15,"shots":10,"cost":5000},
    "Nova":{"damage":18,"shots":12,"cost":7000},
    "Omega":{"damage":22,"shots":15,"cost":10000},
    }
    
    owned=set(profile.get("owned_planes", ["Blaster"]))
    current_weapon=profile.get("selected_plane", "Blaster")
    
    player=pygame.Rect(W//2,H-120,60,60)
    hp=250
    score=0
    coins=save["coins"]
    
    stage=1
    kills=0
    level=1
    xp_shots = 0
    
    bullets=[]
    enemy_bullets=[]
    enemies=[]
    powerups=[]
    explosions=[]
    
    stars=[[random.randint(0,W),random.randint(0,H)] for _ in range(150)]
    
    shop=False
    boss=None
    
    def explosion(x,y):
        for _ in range(25):
            explosions.append([x,y,random.randint(-6,6),random.randint(-6,6),40])
    
    def draw_player_ship(screen, player, current_weapon):
        cx = player.centerx
        x,y,w,h = player.x, player.y, player.width, player.height

        if current_weapon=="Falcon":
            color=(0,180,255)
        elif current_weapon=="Raptor":
            color=(255,60,60)
        elif current_weapon=="Phoenix":
            color=(255,180,0)
        elif current_weapon=="Titan":
            color=(140,140,140)
        elif current_weapon=="Nova":
            color=(180,0,255)
        elif current_weapon=="Omega":
            color=(30,30,30)
        else:
            color=(190,190,210)

        pygame.draw.polygon(screen,color,[
            (cx,y),(x+10,y+55),(x+w-10,y+55),(cx,y+h)
        ])

        pygame.draw.ellipse(screen,(0,220,255),(cx-10,y+10,20,25))

        if current_weapon in ("Falcon","Raptor"):
            pygame.draw.polygon(screen,color,[
                (cx-5,y+35),(x-35,y+55),(x+15,y+50)
            ])
            pygame.draw.polygon(screen,color,[
                (cx+5,y+35),(x+w+35,y+55),(x+w-15,y+50)
            ])
        elif current_weapon in ("Phoenix","Nova"):
            pygame.draw.polygon(screen,color,[
                (cx-5,y+30),(x-45,y+60),(x+15,y+45)
            ])
            pygame.draw.polygon(screen,color,[
                (cx+5,y+30),(x+w+45,y+60),(x+w-15,y+45)
            ])
        elif current_weapon in ("Titan","Omega"):
            pygame.draw.rect(screen,color,(x-10,y+25,w+20,20))

        pygame.draw.circle(screen,(255,140,0),(cx-10,y+h),5)
        pygame.draw.circle(screen,(255,140,0),(cx+10,y+h),5)

    game_over=False
    victory=False
    running=True
    
    while running:
    
        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                running=False
    
            if e.type==pygame.KEYDOWN:
    
                if e.key==pygame.K_TAB:
                    shop=not shop
    
                if e.key==pygame.K_SPACE and not shop:
                    w=WEAPONS[current_weapon]
    
                    total_shots = w["shots"] + xp_shots
    
                    for i in range(total_shots):
                        bullets.append([
                            player.centerx-(total_shots*10)+i*20,
                            player.y,
                            w["damage"]
                        ])
    
                if shop:
                    keys=[pygame.K_1,pygame.K_2,pygame.K_3,
                          pygame.K_4,pygame.K_5,pygame.K_6]
    
                    for idx,key in enumerate(keys):
                        if e.key==key:
                            name=list(WEAPONS.keys())[idx]
    
                            if name in owned:
                                current_weapon=name
                                save_profile()
                            elif coins>=WEAPONS[name]["cost"]:
                                coins-=WEAPONS[name]["cost"]
                                owned.add(name)
                                current_weapon=name
                                save_profile()
                
            if e.type == pygame.MOUSEBUTTONDOWN and not shop:
    
                if e.button == 1:
    
                    w = WEAPONS[current_weapon]
    
                    total_shots = w["shots"] + xp_shots
    
                    for i in range(total_shots):
                        bullets.append([
                            player.centerx - (total_shots * 10) + i * 20,
                            player.y,
                            w["damage"]
                        ])
    
        if shop:
            screen.fill((10,10,40))
            screen.blit(BIG.render("SHOP",1,(255,255,0)),(500,50))
    
            y=170
            for i,(name,data) in enumerate(WEAPONS.items()):
                txt=f"{i+1}. {name} Cost:{data['cost']} Dmg:{data['damage']} Shots:{data['shots']}"
                color=(0,255,0) if name in owned else (255,255,255)
                screen.blit(FONT.render(txt,1,color),(120,y))
                y+=70
    
            screen.blit(FONT.render("TAB = Back",1,(0,255,255)),(120,650))
            pygame.display.flip()
            continue
    
        keys=pygame.key.get_pressed()
    
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x-=8
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x+=8
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y-=8
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y+=8
    
        player.x=max(0,min(W-player.width,player.x))
        player.y=max(0,min(H-player.height,player.y))
    
        # Stage Progression
    
        if stage==1 and kills>=20:
            stage=2
    
        elif stage==2 and kills>=50:
            stage=3
    
        elif stage==3 and kills>=90:
            stage=4
    
        elif stage==4 and kills>=140:
            stage=5
    
        elif stage==5 and kills>=200:
            stage=6
    
        elif stage==6 and kills>=270:
            stage=7
    
        elif stage==7 and kills>=350:
            stage=8
    
        elif stage==8 and kills>=440:
            stage=9
    
        elif stage==9 and kills>=540:
            stage=10
    
        elif stage==10 and kills>=650:
            stage=11
    
        elif stage==11 and kills>=770:
            stage=12
    
        elif stage==12 and kills>=900:
            stage=13
    
        elif stage==13 and kills>=1040:
            stage=14
    
        elif stage==14 and kills>=1190:
            stage=15
    
        elif stage==15 and kills>=1350:
            stage=16
    
        elif stage==16 and kills>=1520:
            stage=17
    
        elif stage==17 and kills>=1700:
            stage=18
    
        elif stage==18 and kills>=1890:
            stage=19
    
        elif stage==19 and kills>=2090:
            stage=20
    
        if stage > 20:
            victory=True
    
        if boss is None and level%5==0 and score>0:
            boss={
                "rect":pygame.Rect(W//2-140,80,280,150),
                "hp":500+level*100,
                "maxhp":500+level*100,
            }
    
        if boss is None and random.randint(1,max(6,22-level))==1:
            enemy_type=random.choice([
                "scout",
                "fighter",
                "destroyer",
                "interceptor",
                "elite"
            ])
            if enemy_type=="scout":
                enemy_hp=1
                enemy_speed=5
    
            elif enemy_type=="fighter":
                enemy_hp=2
                enemy_speed=4
    
            elif enemy_type=="interceptor":
                enemy_hp=4
                enemy_speed=6
    
            elif enemy_type=="destroyer":
                enemy_hp=5
                enemy_speed=2
    
            else: # elite
                enemy_hp=6
                enemy_speed=3
            enemies.append({
                "type":enemy_type,
                "rect":pygame.Rect(random.randint(0,W-50),-50,50,50),
                "hp":enemy_hp+level//2,
                "speed":enemy_speed+level*0.15
                
            })
    
        if random.randint(1,350)==1:
            powerups.append({
                "rect":pygame.Rect(random.randint(0,W-30),-30,30,30),
                "type":random.choice(["heal","coins","boost"])
            })
    
        for s in stars:
            s[1]+=2
            if s[1]>H:
                s[0]=random.randint(0,W)
                s[1]=0
    
        for b in bullets[:]:
            b[1]-=14
            if b[1]<0:
                bullets.remove(b)
    
        for en in enemies[:]:
            en["rect"].y+=en["speed"]
    
            if random.randint(1,120)==1:
                enemy_bullets.append(
                    pygame.Rect(en["rect"].centerx,en["rect"].bottom,6,12)
                )
    
            if en["rect"].colliderect(player):
                hp-=15
                explosion(en["rect"].centerx,en["rect"].centery)
                enemies.remove(en)
    
        for eb in enemy_bullets[:]:
            eb.y+=10
    
            if eb.colliderect(player):
                hp-=8
                enemy_bullets.remove(eb)
            elif eb.y>H:
                enemy_bullets.remove(eb)
    
        for p in powerups[:]:
            p["rect"].y+=4
    
            if p["rect"].colliderect(player):
    
                if p["type"]=="heal":
                    hp=min(250,hp+50)
                elif p["type"]=="coins":
                    coins+=100
                elif p["type"]=="boost":
                    score+=15
    
                powerups.remove(p)
    
        for b in bullets[:]:
            br=pygame.Rect(b[0],b[1],6,16)
    
            for en in enemies[:]:
                if br.colliderect(en["rect"]):
                    en["hp"]-=b[2]
    
                    if b in bullets:
                        bullets.remove(b)
    
                    if en["hp"]<=0:
                        score+=1
                        coins+=2
                        kills+=1
                        xp_shots = score // 10
                        explosion(en["rect"].centerx,en["rect"].centery)
                        enemies.remove(en)
                    break
    
            if boss and br.colliderect(boss["rect"]):
                boss["hp"]-=b[2]
                if b in bullets:
                    bullets.remove(b)
    
        if boss and boss["hp"]<=0:
            score+=150
            coins+=300
            explosion(boss["rect"].centerx,boss["rect"].centery)
            boss=None
    
        for ex in explosions[:]:
            ex[0]+=ex[2]
            ex[1]+=ex[3]
            ex[4]-=1
            if ex[4]<=0:
                explosions.remove(ex)
    
            if hp<=0:
    
                save["coins"]=coins
                save["highscore"]=max(save["highscore"],score)
                save_game(save)
    
                game_over=True
        screen.fill((0,0,15))
    
        for s in stars:
            pygame.draw.circle(screen,(255,255,255),s,1)
    
        draw_player_ship(screen, player, current_weapon)

        # ===== ULTRA JET =====
    
        # سایه
        pygame.draw.polygon(screen,(15,15,15),[
            (player.centerx+10,player.y+10),
            (player.x+15,player.y+60),
            (player.x+player.width-15,player.y+60),
            (player.centerx+10,player.y+player.height+10)
        ])
    
        # بدنه اصلی
        pygame.draw.polygon(screen,(190,190,210),[
            (player.centerx,player.y),
            (player.x+15,player.y+55),
            (player.x+25,player.y+55),
            (player.x+player.width-25,player.y+55),
            (player.x+player.width-15,player.y+55),
            (player.centerx,player.y+player.height)
        ])
    
        # خطوط فلزی
        pygame.draw.line(
            screen,
            (255,255,255),
            (player.centerx,player.y+5),
            (player.centerx,player.y+player.height-10),
            3
        )
    
        pygame.draw.line(
            screen,
            (120,120,140),
            (player.centerx-8,player.y+15),
            (player.centerx-8,player.y+45),
            2
        )
    
        pygame.draw.line(
            screen,
            (120,120,140),
            (player.centerx+8,player.y+15),
            (player.centerx+8,player.y+45),
            2
        )
    
        # کابین
        pygame.draw.ellipse(
            screen,
            (0,180,255),
            (player.centerx-12,player.y+10,24,30)
        )
    
        # انعکاس نور روی کابین
        pygame.draw.ellipse(
            screen,
            (220,255,255),
            (player.centerx-6,player.y+14,6,10)
        )
    
        # بال چپ
        pygame.draw.polygon(screen,(80,120,255),[
            (player.centerx-5,player.y+35),
            (player.x-35,player.y+55),
            (player.x+15,player.y+50)
        ])
    
        # بال راست
        pygame.draw.polygon(screen,(80,120,255),[
            (player.centerx+5,player.y+35),
            (player.x+player.width+35,player.y+55),
            (player.x+player.width-15,player.y+50)
        ])
    
        # دم عمودی
        pygame.draw.polygon(screen,(120,120,160),[
            (player.centerx,player.y+18),
            (player.centerx-8,player.y+40),
            (player.centerx+8,player.y+40)
        ])
    
        # موتور چپ
        pygame.draw.circle(
            screen,
            (255,255,255),
            (player.centerx-12,player.y+player.height-2),
            6
        )
    
        # موتور راست
        pygame.draw.circle(
            screen,
            (255,255,255),
            (player.centerx+12,player.y+player.height-2),
            6
        )
    
        # AFTERBURNER
        for i in range(12):
    
            pygame.draw.circle(
                screen,
                (
                    255,
                    random.randint(80,255),
                    random.randint(0,80)
                ),
                (
                    player.centerx+random.randint(-18,18),
                    player.y+player.height+random.randint(0,35)
                ),
                random.randint(2,8)
            )
    
        # نور آبی موتور
        for i in range(8):
    
            pygame.draw.circle(
                screen,
                (
                    0,
                    random.randint(150,255),
                    255
                ),
                (
                    player.centerx+random.randint(-15,15),
                    player.y+player.height+random.randint(0,25)
                ),
                random.randint(2,5)
            )
    
        # هاله نئونی
        pygame.draw.circle(
            screen,
            (0,255,255),
            (player.centerx,player.centery),
            45,
            1
        )
    
        pygame.draw.circle(
            screen,
            (0,180,255),
            (player.centerx,player.centery),
            35,
            1
        )
    
        pygame.draw.rect(
            screen,
            (255,0,0),
            (player.x, player.y - 12, 60, 6)
        )
    
        pygame.draw.rect(
            screen,
            (0,255,0),
            (player.x, player.y - 12, int((hp/250)*60), 6)
        )    
        for en in enemies:
    
            x=en["rect"].x
            y=en["rect"].y
            w=en["rect"].width
            h=en["rect"].height
    
            if en["type"]=="scout":
    
                pygame.draw.polygon(screen,(0,255,255),[
                    (x+w//2,y),
                    (x,y+h),
                    (x+w,y+h)
                ])
    
                pygame.draw.circle(
                    screen,
                    (255,255,255),
                    (x+w//2,y+h//2),
                    4
                )
    
            elif en["type"]=="fighter":
    
                pygame.draw.polygon(screen,(255,50,50),[
                    (x+w//2,y),
                    (x,y+h//2),
                    (x+10,y+h),
                    (x+w-10,y+h),
                    (x+w,y+h//2)
                ])
    
                pygame.draw.rect(
                    screen,
                    (255,180,180),
                    (x+w//2-4,y+10,8,20)
                )
    
            elif en["type"]=="interceptor":
    
                pygame.draw.polygon(screen,(255,255,0),[
                    (x+w//2,y),
                    (x,y+20),
                    (x+8,y+h),
                    (x+w-8,y+h),
                    (x+w,y+20)
                ])
    
                pygame.draw.line(
                    screen,
                    (255,255,255),
                    (x+w//2,y),
                    (x+w//2,y+h),
                    2
                )
    
            elif en["type"]=="destroyer":
    
                pygame.draw.rect(
                    screen,
                    (180,180,180),
                    (x,y,w,h)
                )
    
                pygame.draw.rect(
                    screen,
                    (255,0,0),
                    (x+10,y+10,w-20,h-20)
                )
    
                pygame.draw.circle(
                    screen,
                    (255,255,0),
                    (x+w//2,y+h//2),
                    6
                )
    
            elif en["type"]=="elite":
    
                pygame.draw.polygon(screen,(255,0,255),[
                    (x+w//2,y),
                    (x,y+15),
                    (x,y+h-10),
                    (x+w//2,y+h),
                    (x+w,y+h-10),
                    (x+w,y+15)
    
                    
                ])
    
                pygame.draw.circle(
                    screen,
                    (0,255,255),
                    (x+w//2,y+h//2),
                    8
                )
    
                pygame.draw.circle(
                    screen,
                    (255,255,255),
                    (x+w//2,y+h//2),
                    3
                )
    
        if boss:
            pygame.draw.rect(screen,(255,0,255),boss["rect"])
            pygame.draw.rect(screen,(80,80,80),(250,20,700,20))
            pygame.draw.rect(screen,(255,0,255),
                             (250,20,int(700*boss["hp"]/boss["maxhp"]),20))
    
        for b in bullets:
            pygame.draw.rect(screen,(255,255,0),(b[0],b[1],6,16))
    
        for eb in enemy_bullets:
            pygame.draw.rect(screen,(255,100,100),eb)
    
        for p in powerups:
            color=(0,255,0)
            if p["type"]=="coins": color=(255,255,0)
            if p["type"]=="boost": color=(0,255,255)
            pygame.draw.circle(screen,color,p["rect"].center,15)
    
        for ex in explosions:
            pygame.draw.circle(screen,(255,150,0),
                               (int(ex[0]),int(ex[1])),4)
    
        pygame.draw.rect(screen,(60,60,60),(10,10,250,20))
        pygame.draw.rect(screen,(0,255,0),(10,10,hp,20))
    
        screen.blit(FONT.render(f"HP:{hp}",1,(255,255,255)),(270,10))
        screen.blit(FONT.render(f"Score:{score}",1,(255,255,255)),(10,40))
        screen.blit(FONT.render(f"Level:{level}",1,(255,255,255)),(10,70))
        screen.blit(FONT.render(f"Coins:{coins}",1,(255,255,0)),(10,100))
        screen.blit(
            FONT.render(
                f"Weapon:{current_weapon}  +Shots:{xp_shots}",
                1,
                (0,255,255)
            ),
            (10,130)
        )
        screen.blit(FONT.render("TAB=SHOP",1,(255,255,255)),(10,160))
        pygame.display.flip()
        clock.tick(60)
        if game_over:
    
            screen.fill((10,10,30))
    
            txt1 = BIG.render("GAME OVER",True,(255,50,50))
            txt2 = FONT.render("R = Retry",True,(255,255,255))
            txt3 = FONT.render("ESC = Exit",True,(255,255,255))
    
            screen.blit(txt1,(430,250))
            screen.blit(txt2,(500,350))
            screen.blit(txt3,(500,400))
    
        if victory:
    
            screen.fill((0,20,40))
    
            screen.blit(
                BIG.render("YOU WIN!",True,(255,255,0)),
                (430,180)
            )
    
            screen.blit(
                FONT.render(
                    "N = Next Stage",
                    True,
                    (255,255,255)
                ),
                (470,300)
            )
    
            screen.blit(
                FONT.render(
                    "R = Replay",
                    True,
                    (255,255,255)
                ),
                (470,340)
            )
    
            screen.blit(
                FONT.render(
                    "ESC = Exit",
                    True,
                    (255,255,255)
                ),
                (470,380)
            )
    
            pygame.display.flip()
    
            wait=True
    
            while wait:
    
                for e in pygame.event.get():
    
                    if e.type==pygame.KEYDOWN:
    
                        if e.key==pygame.K_r:
    
                            os.execl(
                                sys.executable,
                                sys.executable,
                                *sys.argv
                            )
    
                        elif e.key==pygame.K_n:
    
                            stage += 1
                            victory=False
                            wait=False
    
                        elif e.key==pygame.K_ESCAPE:
    
                            pygame.quit()
                            quit()
    
        pygame.display.flip()
    
        if game_over:
            waiting=True
    
            while waiting:
    
                for e in pygame.event.get():
    
                    if e.type==pygame.QUIT:
                        pygame.quit()
                        quit()
    
                    if e.type==pygame.KEYDOWN:
    
                        if e.key==pygame.K_r:
                            os.execl(
                                sys.executable,
                                sys.executable,
                                *sys.argv
                            )
    
                        elif e.key==pygame.K_ESCAPE:
                            pygame.quit()
                            quit()
    
            pygame.display.flip()
            clock.tick(60)
    
    pygame.quit()