# Créé par mans, le 17/05/2024 en Python 3.7
import pyxel, random

class Ennemy:
    def __init__(self):
        self.position = [0, 0]
        self.vie = 100
        nombre=[5,10,15]
        self.damage = random.choice(nombre)
        self.taille=3*self.damage
        self.color = 8
        self.direction = 0

    def draw(self):
        if self.taille == 45:
            pyxel.blt(*self.position,0, 0, 112, 47, 47, 0)

        elif self.taille==30:
            pyxel.blt(*self.position,0, 0, 64, 30, 30, 0)

        elif self.taille == 15:
            pyxel.blt(*self.position,0, 0, 96, 15, 15, 0)

class Vaisseau:
    def __init__(self):
        pass


class Jeu:
    def __init__(self):

        # taille de la fenetre 500x350 pixels
        # ne pas modifier
        pyxel.init(500, 350, title="PouSurviv0r")


        pyxel.mouse(True)

        # position initiale du vaisseau ici au milieu
        self.vaisseau_x = 250
        self.vaisseau_y = 175

        # viesd
        self.vies = 100
        self.viesmax = 100
        self.heal_amount = 10
        self.heal_cooldown = 240
        self.heal_timer = 0

        #gros tir:
        self.tir_cooldown = 100
        self.tir_timer = 0

        self.grostircooldown=5
        self.grostir_timer=0

        self.tir4_cooldown = 50
        self.tir4_timer = 0

        #Mana
        self.Mana = 100
        self.ManaMax = 100

        # initialisation des tirs
        self.tirs_liste = []

        self.grostirs_liste = []

        self.tirs4_liste=[]

        # initialisation des ennemis
        self.ennemis_liste = []

        # initialisation des explosions
        self.explosions_liste = []

        self.direction_tir = (0, -1)  # Direction par défaut: vers le haut

        self.ennemistues = 0

        self.menu=True

        pyxel.load("pou.pyxres")

        pyxel.run(self.update, self.draw)



    def heal(self):
        if pyxel.btnp(pyxel.KEY_E) and self.heal_timer <= 0:  # Utiliser une touche différente pour le soin, ici "E"
            # Ajouter le montant de guérison aux points de vie
            self.vies += self.heal_amount
            # Limiter les points de vie au maximum
            if self.vies > self.viesmax:
                self.vies = self.viesmax
            self.heal_timer = self.heal_cooldown

    def update_heal_cooldown(self):
        if self.heal_timer > 0:
            self.heal_timer -= 1

    def update_tir4_cooldown(self):
        if self.tir4_timer > 0:
            self.tir4_timer -= 1

    def update_tir_cooldown(self):
        if self.tir_timer > 0:
            self.tir_timer -= 1

    def update_grostircooldown(self):
        if self.grostir_timer > 0:
            self.grostir_timer -= 1

    def ennemis_suivre_vaisseau(self):
        for ennemi in self.ennemis_liste:
            # Calculer la direction du vaisseau vers l'ennemi
            dx = self.vaisseau_x - ennemi.position[0]
            dy = self.vaisseau_y - ennemi.position[1]

            # Normaliser le vecteur direction pour obtenir une vitesse constante
            norm = (dx ** 2 + dy ** 2) ** 0.5
            if norm != 0:
                dx /= norm
                dy /= norm

            # Déplacer l'ennemi dans la direction du vaisseau
            ennemi.position[0] += dx * 2  # Ajustez la vitesse de déplacement selon
            ennemi.position[1] += dy * 2


    def vaisseau_deplacement(self):
        """déplacement avec les touches de directions"""

        if (pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D)) and self.vaisseau_x < 465:
            self.vaisseau_x += 7
            self.direction_tir = (1, 0)  # Vers la droite

        if (pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_Q)) and self.vaisseau_x > 5:
            self.vaisseau_x -= 7
            self.direction_tir = (-1, 0)  # Vers la gauche

        if (pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_S)) and self.vaisseau_y < 315:
            self.vaisseau_y += 7
            self.direction_tir = (0, 1)  # Vers le bas

        if (pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_Z)) and self.vaisseau_y > 5:
            self.vaisseau_y -= 7
            self.direction_tir = (0, -1)  # Vers le haut

    def grostirs_creation(self):
        """création d'un gros tir"""
        if pyxel.btnr(pyxel.MOUSE_BUTTON_RIGHT) and self.tir_timer <= 0:
            if self.direction_tir == (1, 0):
                self.grostirs_liste.append([self.vaisseau_x + 15, self.vaisseau_y, self.direction_tir])
                self.tir_timer = self.tir_cooldown
                self.grostir_timer = self.grostircooldown

            elif self.direction_tir == (-1, 0):
                self.grostirs_liste.append([self.vaisseau_x- 270, self.vaisseau_y, self.direction_tir])
                self.tir_timer = self.tir_cooldown
                self.grostir_timer = self.grostircooldown

            elif self.direction_tir == (0, 1):
                self.grostirs_liste.append([self.vaisseau_x , self.vaisseau_y +15, self.direction_tir])
                self.tir_timer = self.tir_cooldown
                self.grostir_timer = self.grostircooldown

            elif self.direction_tir == (0, -1):
                self.grostirs_liste.append([self.vaisseau_x , self.vaisseau_y-270, self.direction_tir])
                self.tir_timer = self.tir_cooldown
                self.grostir_timer = self.grostircooldown


    def tirs_creation(self):
        """création d'un tir"""

        if pyxel.btnr(pyxel.MOUSE_BUTTON_LEFT) :
            if self.direction_tir == (1, 0) or self.direction_tir == (-1, 0):
                self.tirs_liste.append([self.vaisseau_x + 15, self.vaisseau_y + 15, self.direction_tir])
            elif self.direction_tir == (0, -1) or self.direction_tir == (0, 1):
                self.tirs_liste.append([self.vaisseau_x + 15, self.vaisseau_y - 10, self.direction_tir])

    def tirs4_creation(self):
        """création d'un tir avec la barre d'espace"""
        if pyxel.btnr(pyxel.KEY_SPACE) and self.tir4_timer <= 0:
            # Créer un tir vers la droite
            self.tirs4_liste.append([self.vaisseau_x + 15, self.vaisseau_y + 15, (1, 0)])
            # Créer un tir vers la gauche
            self.tirs4_liste.append([self.vaisseau_x + 15, self.vaisseau_y + 15, (-1, 0)])
            # Créer un tir vers le haut
            self.tirs4_liste.append([self.vaisseau_x + 15, self.vaisseau_y + 15, (0, -1)])
            # Créer un tir vers le bas
            self.tirs4_liste.append([self.vaisseau_x + 15, self.vaisseau_y + 15, (0, 1)])
            self.tir4_timer = self.tir4_cooldown


    def tirs_deplacement(self):
        """déplacement des tirs vers le haut et suppression s'ils sortent du cadre"""

        for tir in self.tirs_liste:
            tir[0] += tir[2][0] * 10 # tir[2][0] x dans la direction et 10 c'est la vitesse du tir
            tir[1] += tir[2][1] * 10
            # Si le tir sort du cadre, le supprimer
            if tir[0] < 0 or tir[0] > 500 or tir[1] < 0 or tir[1] > 350:
                self.tirs_liste.remove(tir)

    def grostirs_deplacement(self):
        """déplacement des gros tirs vers le haut et suppression s'ils sortent du cadre"""

        for tir in self.grostirs_liste:
            tir[0] += tir[2][0] * 5 # tir[2][0] x dans la direction et 10 c'est la vitesse du tir
            tir[1] += tir[2][1] * 5
            # Si le tir sort du cadre, le supprimer
            if self.grostir_timer == self.grostircooldown:
                self.grostirs_liste.remove(tir)
                self.grostircooldown =5

    def tirs4_deplacement(self):
        """déplacement des gros tirs vers le haut et suppression s'ils sortent du cadre"""
        for tir in self.tirs4_liste:
            tir[0] += tir[2][0] * 10  # Déplacement horizontal
            tir[1] += tir[2][1] * 10  # Déplacement vertical
            # Supprimer le tir s'il sort du cadre
            if tir[0] < 0 or tir[0] > 500 or tir[1] < 0 or tir[1] > 350:
                self.tirs4_liste.remove(tir)


    def vagues_ennemis(self):
        a=pyxel.frame_count % 35
        if self.ennemistues <= 2:
            a=pyxel.frame_count % 30
            return a

        elif self.ennemistues >= 8:
            a=pyxel.frame_count % 25
            return a

        elif self.ennemistues >= 10:
            a=pyxel.frame_count % 20
            return a

        elif self.ennemistues >= 12:
            a=pyxel.frame_count % 10
            return a
        return a


    def ennemis_creation(self):
        """création aléatoire des ennemis"""

        # un ennemi par seconde
        if self.vagues_ennemis() == 0:

            ennemi = Ennemy()  # create ennemy

            dir=random.randint(0,3)
            if dir==0:
                ennemi.position = [random.randint(0, 500), 0]   #(0,120)= le nombre de pixel en largeur (comme de coordonnées--> le deuxieme 0 c'est pour la hauteur d'apparition)
                ennemi.direction = dir
                self.ennemis_liste.append(ennemi)

            elif dir==1:
                ennemi.position = [0, random.randint(0, 350)]
                ennemi.direction = dir
                self.ennemis_liste.append(ennemi)

            elif dir==2:
                ennemi.position = [500, random.randint(0, 350)]
                ennemi.direction = dir
                self.ennemis_liste.append(ennemi)

            elif dir==3:
                ennemi.position = [random.randint(0, 500), 350]
                ennemi.direction = dir
                self.ennemis_liste.append(ennemi)


    def ennemis_deplacement(self):
        """déplacement des ennemis vers le haut et suppression s'ils sortent du cadre"""

        for ennemi in self.ennemis_liste:
            if ennemi.direction == 0:
                ennemi.position[1] += 6  # vers le bas
                if ennemi.position[1] > 350:
                    self.ennemis_liste.remove(ennemi)
            elif ennemi.direction == 1:
                ennemi.position[0] += 6  # vers la droite
                if ennemi.position[0] > 500:
                    self.ennemis_liste.remove(ennemi)
            elif ennemi.direction == 2:
                ennemi.position[0] -= 6  # vers la gauche
                if ennemi.direction < -30:
                    self.ennemis_liste.remove(ennemi)
            elif ennemi.direction == 3:
                ennemi.position[1] -= 6  # vers le haut
                if ennemi.position[1] < -30:
                    self.ennemis_liste.remove(ennemi)


    def vaisseau_suppression(self):
        """disparition du vaisseau et d'un ennemi si contact"""

        for ennemi in self.ennemis_liste:
            if ennemi.position[0] <= self.vaisseau_x+30 and ennemi.position[1] <= self.vaisseau_y+30 and ennemi.position[0]+ennemi.taille >= self.vaisseau_x and ennemi.position[1]+ennemi.taille >= self.vaisseau_y:
                self.ennemis_liste.remove(ennemi)
                self.vies -= ennemi.damage
                # on ajoute l'explosion
                self.explosions_creation(self.vaisseau_x, self.vaisseau_y)


    def ennemis_suppression(self):
        """disparition d'un ennemi et d'un tir si contact"""

        for ennemi in self.ennemis_liste:
            for tir in self.tirs_liste:
                if ennemi.position[0] <= tir[0]+10 and ennemi.position[0]+ennemi.taille >= tir[0] and ennemi.position[1]+ennemi.taille >= tir[1] and ennemi.position[1] <= tir[1]+10: # hitbox de l'ennemi + vérifie si je le tir touche l'ennemi
                    self.ennemis_liste.remove(ennemi)
                    self.tirs_liste.remove(tir)
                    # on ajoute l'explosion
                    self.explosions_creation(ennemi.position[0], ennemi.position[1])
                    self.ennemistues += 1

            for grostir in self.grostirs_liste:
                if grostir[2] == (1, 0) or grostir[2] == (-1, 0):
                    if ennemi.position[0] <= grostir[0]+300 and ennemi.position[0]+ennemi.taille >= grostir[0] and ennemi.position[1]+ennemi.taille >= grostir[1] and ennemi.position[1] <= grostir[1]+30: # hitbox de l'ennemi + vérifie si je le grostir touche l'ennemi
                        self.ennemis_liste.remove(ennemi)
                        # on ajoute l'explosion
                        self.explosions_creation(ennemi.position[0], ennemi.position[1])
                        self.ennemistues += 1

                elif grostir[2] == (0, -1) or grostir[2] == (0, 1):
                    if ennemi.position[0] <= grostir[0]+30 and ennemi.position[0]+ennemi.taille >= grostir[0] and ennemi.position[1]+ennemi.taille >= grostir[1] and ennemi.position[1] <= grostir[1]+300: # hitbox de l'ennemi + vérifie si je le grostir touche l'ennemi
                        self.ennemis_liste.remove(ennemi)
                        # on ajoute l'explosion
                        self.explosions_creation(ennemi.position[0], ennemi.position[1])
                        self.ennemistues += 1

            """if ennemi in self.grostirs_liste:
                self.ennemis_liste.remove(ennemi)
                # on ajoute l'explosion
                self.explosions_creation(ennemi.position[0], ennemi.position[1])
                self.ennemistues += 1"""


            for tirs4 in self.tirs4_liste:
                if ennemi.position[0] <= tirs4[0]+10 and ennemi.position[0]+ennemi.taille >= tirs4[0] and ennemi.position[1]+ennemi.taille >= tirs4[1] and ennemi.position[1] <= tirs4[1]+10: # hitbox de l'ennemi + vérifie si je le grostir touche l'ennemi
                    self.ennemis_liste.remove(ennemi)
                    self.tirs4_liste.remove(tirs4)
                    # on ajoute l'explosion
                    self.explosions_creation(ennemi.position[0], ennemi.position[1])
                    self.ennemistues += 1


    def explosions_creation(self, x, y):
        """explosions aux points de collision entre deux objets"""
        self.explosions_liste.append([x, y, 0])


    def explosions_animation(self):
        """animation des explosions"""
        for explosion in self.explosions_liste:
          explosion[2] +=10
          if explosion[2] == 120:
              self.explosions_liste.remove(explosion)


    # =====================================================
    # == UPDATE
    # =====================================================
    def update(self):
        """mise à jour des variables (30 fois par seconde)"""

        if self.menu:
            if pyxel.btnr(pyxel.KEY_RETURN) :
                self.menu = False

        # deplacement du vaisseau
        self.vaisseau_deplacement()

        # creation des tirs en fonction de la position du vaisseau
        self.tirs_creation()

        # mise a jour des positions des tirs
        self.tirs_deplacement()

        # creation des ennemis
        self.ennemis_creation()

        # mise a jour des positions des ennemis
        self.ennemis_deplacement()

        # suppression des ennemis et tirs si contact
        self.ennemis_suppression()

        # suppression du vaisseau et ennemi si contact
        self.vaisseau_suppression()

        # evolution de l'animation des explosions
        self.explosions_animation()

        # creation des tirs en fonction de la position du vaisseau
        self.grostirs_creation()

        # mise a jour des positions des gros tirs
        self.grostirs_deplacement()

        self.tirs4_creation()

        self.tirs4_deplacement()

        self.heal()

        self.update_heal_cooldown()

        self.update_tir_cooldown()

        self.update_tir4_cooldown()

        self.update_grostircooldown()

        self.ennemis_suivre_vaisseau()


    # =====================================================
    # == DRAW
    # =====================================================
    def draw(self):
        """création et positionnement des objets (30 fois par seconde)"""
        if self.menu == True:
            pyxel.cls(1)
            pyxel.text(5,5, 'Bienvenue sur POUR SURVIVOR',7)
            pyxel.text(5,12,"Les contrôles: ZQSD pour se déplacer",7)
            pyxel.text(5,19,"Clic gauche pour tirer",7)
            pyxel.text(5,33,"Clic droit pour tirer un gros tir",7)
            pyxel.text(5,26,"Espace pour tirer un tir dans chaque direction",7)
            pyxel.text(5,40,"E pour se soigner",7)

        if self.menu == False:
            pyxel.cls(1)
            pyxel.bltm(0,0,0,0,0,500,350) #fond dessin

           # si le vaisseau possede des vies le jeu continue
            if self.vies > 0:

                 # tirs
                for tir in self.tirs_liste:
                    if tir[2] == (1, 0) or tir[2] == (-1, 0):  # Horizontal
                        pyxel.rect(tir[0], tir[1], 10, 2, 10)

                    elif tir[2] == (0, -1) or tir[2] == (0, 1):  # Vertical
                        pyxel.rect(tir[0], tir[1], 2, 10, 10)

                #gros tirs
                for grostir in self.grostirs_liste:
                    if grostir[2] == (1, 0) or grostir[2] == (-1, 0):  # Horizontal
                        pyxel.rect(grostir[0], grostir[1], 300, 30, 10)

                    elif grostir[2] == (0, -1) or grostir[2] == (0, 1):  # Vertical
                        pyxel.rect(grostir[0], grostir[1], 30, 300, 10)

                 # tirs4
                for tir4 in self.tirs4_liste:
                    # Horizontal
                    if tir4[2] == (1, 0) or tir4[2] == (-1, 0):
                        pyxel.rect(tir4[0], tir4[1], 10, 2, 10)
                    # Vertical
                    elif tir4[2] == (0, -1) or tir4[2] == (0, 1):
                        pyxel.rect(tir4[0], tir4[1], 2, 10, 10)
                    # Diagonale haut-gauche
                    elif tir4[2] == (-1, -1):
                        pyxel.rect(tir4[0], tir4[1], 5, 5, 10)
                    # Diagonale haut-droite
                    elif tir4[2] == (1, -1):
                        pyxel.rect(tir4[0]+5, tir4[1], 5, 5, 10)
                    # Diagonale bas-gauche
                    elif tir4[2] == (-1, 1):
                        pyxel.rect(tir4[0], tir4[1]+5, 5, 5, 10)
                    # Diagonale bas-droite
                    elif tir4[2] == (1, 1):
                        pyxel.rect(tir4[0]+5, tir4[1]+5, 5, 5, 10)


                # vaisseau (carre 30x30)

                pyxel.blt(self.vaisseau_x, self.vaisseau_y,0, 0, 0, 30, 30, 0)# creation du personnage avec une image



                 # ennemis
                for ennemi in self.ennemis_liste:
                    ennemi.draw()

                 # explosions (cercles de plus en plus grands)
                for explosion in self.explosions_liste:
                    pyxel.circb(explosion[0]+4, explosion[1]+4, 2*(explosion[2]//4), 8+explosion[2]%3)

                # affichage des HP
                pyxel.text(5,5, 'HP:'+ str(self.vies),7)

                pyxel.text(5,12, 'Potion:'+ str(self.heal_timer),7)

                pyxel.text(5,19, 'Lazer:'+ str(self.tir_timer),7)

                pyxel.text(5,26, '4tirs:'+ str(self.tir4_timer),7)

                # affichage ennemis tués
                pyxel.text(425,5, 'ENNEMIS TUES:'+ str(self.ennemistues),7)

             # sinon: GAME OVER
            else:
                pyxel.text(250,175, 'GAME OVER', 7)

Jeu()


"""

Game play:
tir qui se deplacent selon la direction (Julie) --> FAIT
mobs qui se dirigent vers le perso (malicia) --> FAIT A MOITIER
vague d'ennemis --> FAIT
clique gauche petite attaque --> FAIT
clique droit grosse attaque toutes les 5 secondes (gros laser qui tire en continu et on peut l'utiliser 1 ou 2 fois ou alors toutes les x secondes) --> FAIT A MOITIE
touche (espace) qui nous fait tirer dans toutes les directions --> FAIT
systeme de soin avec objet ou en tuant des ennemis --> FAIT
déplacement en diagonale --> FAIT
systeme de vies (kit de soin) utilisable de maniere limitée (exemple: que 2 fois par partie) --> FAIT
Compétence Passive

Graphisme:
ajouter des images pour les mobs et le personnage
images pour les vies et game over
fond qui bouge quand on bouge
faire une barre de vie


bonus (si on a le temps): rythme avec des bonus


!!!PROBLEMES:!!!
le gros tir tue des mobs aléatoirement

"""
