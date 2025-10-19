
"""
BLANCHET Hugo - 2022

"""
import pygame
from pygame import *
import Level as level
import Ghost as ghost

image1=pygame.image.load("Menu.jpg") #définition de la première image du menu (sans le texte)
image2=pygame.image.load("Menu2.jpg") #définition de la deuxième image du menu (avec le texte)
image3=pygame.image.load("gameover.jpg") #Image de défaite (à la fin de la partie si on perd)
image4=pygame.image.load("Victoire.jpg") #Image de victoire (à la fin si on gagne)
image5=pygame.image.load("fin.jpg") #Pour faire clignoter gameover ou victoire


#variables du niveau
NB_TILES = 40   #nombre de tiles a chager (ici de 00.png à 26.png) 27 au total !!
TITLE_SIZE=32   #definition du dessin (carré)
largeur=32       #hauteur du niveau
hauteur=28      #largeur du niveau
tiles=[]       #liste d'images tiles


#variables de gestion du pacman
pacX=1          #position x du pacman dans le niveau
pacY=1          #position x du pacman dans le niveau
compteurBilles=0


#variables de gestion du fantome
FRAMERATE_FANTOME= 20      #vitesse du fantome chiffre elevé = vitesse lente
NB_DEPLACEMENT_FANTOME =29   #le fantome se deplace sur 9 cases
positionFantome=1 #Le Fantome commence sur la position 1
frameRateCounterFantome=0
posfX=29    #position initiale x du fantome
posfY=1     #position initiale y du fantome


#variables de gestion du fantome2
FRAMERATE_FANTOME2= 16      #vitesse du fantome chiffre elevé = vitesse lente
NB_DEPLACEMENT_FANTOME2 =29   #le fantome se deplace sur 9 cases
positionFantome2=1          #Le Fantome commence sur la position 1
frameRateCounterFantome2=0
posf2X=1    #position initiale x du fantome
posf2Y=8    #position initiale y du fantome


#variables de gestion du fantome3
FRAMERATE_FANTOME3= 12      #vitesse du fantome chiffre elevé = vitesse lente
NB_DEPLACEMENT_FANTOME3 =39   #le fantome se deplace sur 9 cases
positionFantome3=1 #Le Fantome commence sur la position 1
frameRateCounterFantome3=0
posf3X=8    #position initiale x du fantome
posf3Y=11   #position initiale y du fantome


#definition du niveau1
niveau=level.map1

#definition du niveau2
niveau2=level.map2


#Initialisation du parcours du fantôme 1
fantome=ghost.ghost1_1


#Initialisation du parcours du fantôme 2
fantome2=ghost.ghost2_1


#Initialisation du parcours du fantôme 3
fantome3=ghost.ghost3_1


#Initialisation du parcours du fantôme 1 du niveau 2
fantome1b=ghost.ghost1_2

#Initialisation du parcours du fantôme 2 du niveau 2
fantome2b=ghost.ghost2_2


#Initialisation du parcours du fantôme 3 du niveau 2
fantome3b=ghost.ghost3_2


#la taille de la fenetre dépend de la largeur et de la hauteur du niveau
#on rajoute une rangée de 32 pixels en bas de la fentre pour afficher le score d'ou (hauteur +1)


mixer.init()
musique_menu=mixer.Sound("Musique_menu.wav") #Importaion de la musique du menu principal
defaite=mixer.Sound("mort.wav") #Importation du son lors de la perte d'une vie
musique_fond=mixer.Sound("fond.wav") #Importation de la musique de fond pendant la partie
pacgum=mixer.Sound("pacman_sound.wav") #Importation du son pour chaque déplacement


pygame.init()
fenetre = pygame.display.set_mode((largeur*TITLE_SIZE, (hauteur+1)*TITLE_SIZE))
pygame.display.set_caption("Pac-Man")


vie=-1 #On met vie à -1 pour faire tourner le menu en boucle...
musique_menu.play() #Lancement de la musique du menu principal
while vie==-1:
    import time
    fenetre.blit(image1,(0,0)) #Affiche l'image 1
    pygame.display.flip() #Actualise la fenêtre (pour afficher l'image)
    time.sleep(0.8) #Freeze l'écran pendant 0.8 seconde
    fenetre.blit(image2,(0,0)) #Affiche l'image 2
    pygame.display.flip() #Actualise la fenêtre (pour afficher l'image)
    time.sleep(1) #Freeze l'écran pendant 1 seconde
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN: # Si on appuie sur une touche...
            musique_menu.stop() #alors on stop la musique du menu
            vie=3 #...Et on 3 vies... pour sortir de la boucle et lancer la partie
font = pygame.font.Font('freesansbold.ttf', 20)



def chargetiles(tiles):
    """
    fonction permettant de charger les images tiles dans une liste tiles[]
    """
    for n in range(0,NB_TILES):
        #print('data/'+str(n)+'.png')
        tiles.append(pygame.image.load('data/'+str(n)+'.png')) #attention au chemin


def afficheNiveau(niveau):
    """
    affiche le niveau a partir de la liste a deux dimensions niveau[][]
    """
    for y in range(hauteur):
        for x in range(largeur):
            fenetre.blit(tiles[niveau[y][x]],(x*TITLE_SIZE,y*TITLE_SIZE))

def afficheNiveau2(niveau):
    """
    affiche le niveau a partir de la liste a deux dimensions niveau[][]
    """
    for y in range(hauteur):
        for x in range(largeur):
            fenetre.blit(tiles[niveau[y][x]],(x*TITLE_SIZE,y*TITLE_SIZE))


def affichePac(numero):
    """
    affiche le pacman en position pacX et pacY
    """
    fenetre.blit(tiles[numero],(pacX * TITLE_SIZE,pacY * TITLE_SIZE))

def afficheScore(score):
    """
    affiche le score
    """
    scoreAafficher = font.render(str("Score=")+str(score), True, (0, 255, 0))
    fenetre.blit(scoreAafficher,(20,890))

def afficheVie(vie):
    """
    affiche la vie
    """
    for n in range(0,vie):
        fenetre.blit(tiles[34],(900+(35*n),890))

def afficheClef(cle):
    """
    affiche la cle
    """
    clefAafficher = font.render(str("Clef="), True, (0, 255, 0))
    fenetre.blit(clefAafficher,(450,900))
    if cle==0:
        fenetre.blit(tiles[33],(510,890))
    elif cle==1:
        fenetre.blit(tiles[37],(510,890))

def rechercheFantome(fantome,position): #recherche les coord du fantome dans la liste fantome
    """
    recherche les coordonnées du fantome 1 en fonction du numéro de sa postion dans le parcours
    """
    print(position)                     #la position doit etre dans la liste fantome sinon plantage
    for y in range(hauteur-1):
        for x in range(largeur-1):
            if fantome[y][x]==position:
                coodFantome=x,y
    return coodFantome          #les coord du fantome x et y sont dans un tuple coodFantome

def rechercheFantome2(fantome,position): #recherche les coord du fantome dans la liste fantome
    """
    recherche les coordonnées du fantome 2 en fonction du numéro de sa postion dans le parcours
    """
    print(position)                     #la position doit etre dans la liste fantome sinon plantage
    for b in range(hauteur-1):
        for a in range(largeur-1):
            if fantome2[b][a]==position:
                coodFantome=a,b
    return coodFantome          #les coord du fantome x et y sont dans un tuple coodFantome

def rechercheFantome3(fantome,position): #recherche les coord du fantome dans la liste fantome
    """
    recherche les coordonnées du fantome 3 en fonction du numéro de sa postion dans le parcours
    """
    print(position)                     #la position doit etre dans la liste fantome sinon plantage
    for d in range(hauteur-1):
        for c in range(largeur-1):
            if fantome3[d][c]==position:
                coodFantome=c,d
    return coodFantome          #les coord du fantome x et y sont dans un tuple coodFantome


def deplaceFantome(fantome):
    """
    Incrémente automatiquement le déplacement du fantome 1, gère sa vitesse et son affichage
    """
    global frameRateCounterFantome
    global positionFantome
    global posfX,posfY
    global pacX
    global pacY
    global vie
    global p
    if frameRateCounterFantome==FRAMERATE_FANTOME:      #ralenti la viteese du fantome
        posfX,posfY=rechercheFantome(fantome,positionFantome)   #deballage du tuple coordonnées du fantome
        positionFantome+=1
        if positionFantome==NB_DEPLACEMENT_FANTOME:     #un tour est fait donc on passe à la 1ere position
            positionFantome=1
        if posfX==pacX and posfY==pacY:
            vie=vie-1
            defaite.play()
            if niv_Combien==1:
                pacX=1
                pacY=1
                p=14
            elif niv_Combien==2:
                pacX=2
                pacY=1
                p=14
        frameRateCounterFantome=0                   #compteur de vitesse à zero
    fenetre.blit(tiles[15],(posfX * TITLE_SIZE,posfY * TITLE_SIZE)) #affichage du fantome
    frameRateCounterFantome+=5                          #incrémentation du compteur de vitesse

def deplaceFantome2(fantome2):
    """
    Incrémente automatiquement le déplacement du fantome 2, gère sa vitesse et son affichage
    """
    global frameRateCounterFantome2
    global positionFantome2
    global posf2X,posf2Y
    global pacX
    global pacY
    global vie
    global p
    if frameRateCounterFantome2==FRAMERATE_FANTOME2:      #ralenti la viteese du fantome
        posf2X,posf2Y=rechercheFantome2(fantome2,positionFantome2)   #deballage du tuple coordonnées du fantome
        positionFantome2+=1
        if positionFantome2==NB_DEPLACEMENT_FANTOME2:     #un tour est fait donc on passe à la 1ere position
            positionFantome2=1
        if posf2X==pacX and posf2Y==pacY:
            vie=vie-1
            defaite.play()
            if niv_Combien==1:
                pacX=1
                pacY=1
                p=14
            elif niv_Combien==2:
                pacX=2
                pacY=1
                p=14
        frameRateCounterFantome2=0                   #compteur de vitesse à zero
    fenetre.blit(tiles[30],(posf2X * TITLE_SIZE,posf2Y * TITLE_SIZE)) #affichage du fantome
    frameRateCounterFantome2+=4                         #incrémentation du compteur de vitesse

def deplaceFantome3(fantome3):
    """
    Incrémente automatiquement le déplacement du fantome 3, gère sa vitesse et son affichage
    """
    global frameRateCounterFantome3
    global positionFantome3
    global posf3X,posf3Y
    global pacX
    global pacY
    global vie
    global p
    if frameRateCounterFantome3==FRAMERATE_FANTOME3:      #ralenti la viteese du fantome
        posf3X,posf3Y=rechercheFantome3(fantome3,positionFantome3)   #deballage du tuple coordonnées du fantome
        positionFantome3+=1
        if positionFantome3==NB_DEPLACEMENT_FANTOME3:     #un tour est fait donc on passe à la 1ere position
            positionFantome3=1
        if posf3X==pacX and posf3Y==pacY:
            vie=vie-1
            defaite.play()
            if niv_Combien==1:
                pacX=1
                pacY=1
                p=14
            elif niv_Combien==2:
                pacX=2
                pacY=1
                p=14
        frameRateCounterFantome3=0                   #compteur de vitesse à zero
    fenetre.blit(tiles[35],(posf3X * TITLE_SIZE,posf3Y * TITLE_SIZE)) #affichage du fantome
    frameRateCounterFantome3+=4                          #incrémentation du compteur de vitesse


musique_fond.play() #lancement de la musique de fond
chargetiles(tiles)  #chargement des images
p=14 #Orientation du pac-man (vers la droite)
vie=3 #Le joueur à 3 vies
cle=0 #Au début le joueur ne possède pas la clef permettant d'acceder au 2ème niveau
niv_Combien=1 #Soit on est au niveau 1, soit au niveau 2

loop=True
while loop==True:
    if pacX==31 and pacY==16: # Si pac-man a passer la porte...
        niveau=niveau2 #...alors on passe au niveau 2
        niv_Combien=2
        pacX,pacY=2,1 # Il apparait aux coordonnées donné
        musique_fond.stop() #On coupe la musique pour la remettre ensuite au début
        musique_fond.play() #On relance la musique
        fantome=fantome1b
        fantome2=fantome2b
        fantome3=fantome3b
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            loop = False            #fermeture de la fenetre (croix rouge)
        elif event.type == pygame.KEYDOWN:  #une touche a été pressée...laquelle ?
            if event.key == pygame.K_UP:    #est-ce la touche UP
                posY = pacY - 1             #on deplace le pacman vituellement
                posX = pacX
                numeroTile = niveau[posY][posX]       #on regarde le numéro du tile
                print("up",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile == 13 or numeroTile == 16):   #si le tile est une bille ou un fond noir alors le déplacement est possible
                    p=28 #pac-man orienté vers le haut
                    pacgum.play() #son
                    for i in range(0,64000):#Pour rendre le mouvement du pac-man un peu plus fluide...
                        if i%2000==0:
                            fenetre.blit(tiles[39],(pacX * TITLE_SIZE,(pacY * TITLE_SIZE)-i/2000))
                            pygame.display.update()
                    pacY -= 1     #on monte donc il faut décrémenter pacY
                    print("deplacement possible",pacX,pacY)
                elif posfX==pacX and posfY==pacY:
                    vie=vie-1 #Si la position du pac-man corre
                else:
                    print("deplacement impossible")
            elif event.key == pygame.K_DOWN:  #est-ce la touche DOWN
                posY = pacY + 1
                posX = pacX
                numeroTile = niveau[posY][posX]
                print("down",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile == 13 or numeroTile == 16 or numeroTile == 37):
                    p=27 #pac-man orienté vers le bas
                    pacgum.play() #son
                    for i in range(0,64000):#Pour rendre le mouvement du pac-man un peu plus fluide...
                        if i%2000==0:
                            fenetre.blit(tiles[39],(pacX * TITLE_SIZE,(pacY * TITLE_SIZE)+i/2000))
                            pygame.display.update()
                    pacY += 1
                    print("deplacement possible",pacX,pacY)
                elif posfX==pacX and posfY==pacY:
                    vie=vie-1
                else:
                    print("deplacement impossible")
            elif event.key == pygame.K_RIGHT:  #est-ce la touche RIGHT
                posY = pacY
                posX = pacX+1
                numeroTile = niveau[posY][posX]
                print("right",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile == 13 or numeroTile == 16 or numeroTile == 37 or numeroTile==17):
                    p=14 #pac-man orienté vers la droite
                    pacgum.play()
                    for i in range(0,64000):#Pour rendre le mouvement du pac-man un peu plus fluide...
                        if i%2000==0:
                            fenetre.blit(tiles[39],((pacX * TITLE_SIZE)+i/2000,pacY * TITLE_SIZE))
                            pygame.display.update()
                    pacX += 1           #on monte donc il faut décrémenter pacY
                    mouvement="right"   #Variable Tag qui permet de savoir quel mvt a été fait et pour afficher la bonne image du pac man
                    print("deplacement possible",pacX,pacY)
                elif posfX==pacX and posfY==pacY:
                    vie=vie-1
                else:
                    print("deplacement impossible")
            elif event.key == pygame.K_LEFT:  #est-ce la touche LEFT
                posY = pacY
                posX = pacX-1
                numeroTile = niveau[posY][posX]
                print("left",numeroTile,end=':')
                if (numeroTile == 12 or numeroTile == 0 or numeroTile == 13 or numeroTile == 16 or numeroTile == 37):
                    p=29 #pac-man orienté vers la gauche
                    pacgum.play()
                    for i in range(0,64000):#Gestion de la fluidité des mvts
                        if i%2000==0:
                            fenetre.blit(tiles[39],((pacX * TITLE_SIZE)-i/2000,pacY * TITLE_SIZE))
                            pygame.display.update()
                    pacX -= 1
                    print("deplacement possible",pacX,pacY)
                elif posfX==pacX and posfY==pacY:
                    vie=vie-1
                else:
                    print("deplacement impossible")

            elif event.key == pygame.K_ESCAPE or event.unicode == 'q': #touche q pour quitter
                loop = False
            if numeroTile==12:  #si le numero du tile est 12 c'est que l'on est sur une nouvelle bille
                compteurBilles+=1   #alors on incrémente le score
                niveau[posY][posX]=0    #et on efface la bille dans le niveau
                print("nouvelle bille")
            elif numeroTile==13:
                compteurBilles+=10
                niveau[posY][posX]=0
                print("nouvelle super bille")
            elif numeroTile==16:
                compteurBilles+=30
                niveau[posY][posX]=0
                print("nouvelle méga bille")
            elif numeroTile==37:
                cle=1
                niveau[posY][posX]=0
            elif numeroTile==38 and cle==1 and compteurBilles==419: # Si on avance vers la porte et qu'on possède la clé... (419 points)
                niveau[posY][posX]=0 # La porte s'enlève... "elle s'ouvre"
                print("Porte ouverte !")
            else:
                print("fond noir")
        if vie==0: #si le joueur n'a plus de vie...
            for u in range(0,6):
                import time
                fenetre.blit(image5,(0,0)) #Affiche l'image 5
                pygame.display.flip() #Actualise la fenêtre (pour afficher l'image)
                time.sleep(0.8) #Freeze l'écran pendant 0.8 seconde
                fenetre.blit(image3,(0,0)) #Affiche l'image 4
                pygame.display.flip() #Actualise la fenêtre (pour afficher l'image)
                time.sleep(1) #Freeze l'écran pendant 1 seconde
                loop=False #Puis on ferme la fenêtre
        if compteurBilles==811:
            musique_fond.stop()
            musique_menu.play()
            for u in range(0,6):
                import time
                fenetre.blit(image5,(0,0)) #Affiche l'image 5
                pygame.display.flip() #Actualise la fenêtre (pour afficher l'image)
                time.sleep(0.8) #Freeze l'écran pendant 0.8 seconde
                fenetre.blit(image4,(0,0)) #Affiche l'image 4
                pygame.display.flip() #Actualise la fenêtre (pour afficher l'image)
                time.sleep(1) #Freeze l'écran pendant 1 seconde
                loop=False

    fenetre.fill((0,0,0))   #efface la fenetre
    afficheNiveau(niveau)   #affiche le niveau
    affichePac(p)          #affiche la pacman et le score
    deplaceFantome(fantome) #Gère le déplacement du fantome 1
    deplaceFantome2(fantome2) #Gère le déplacement du fantome 2
    deplaceFantome3(fantome3) #Gère le déplacement du fantome 3
    afficheVie(vie) #Affiche la vie en bas à droite de l'écran
    afficheClef(cle)
    afficheScore(compteurBilles) #Affiche le score au fur et à mesure
    pygame.display.update() #mets à jour la fenetre graphique
    
mixer.quit()
pygame.quit()

