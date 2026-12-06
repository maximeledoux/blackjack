from random import shuffle




couleur = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10", "valet", "dame", "roi"]
figure = ["carreau", "pique", "coeur", "trefle"]


"""
creer une valeur pour chaque carte
"""
def valeur(c):
   if c[0] in ["valet", "dame", "roi"]:
      return 10
   elif c[0] == "As":
       return 11
   else:
       return int(c[0])
"""
calcule la valeur de chaque carte
"""


def total_valeur(cards):
   nb_As = 0
   result = 0
   for card in cards:
       value = valeur(card)
       result += value
       if card[0] == "As":
           nb_As += 1
   while result > 21 and nb_As > 0:
       result -= 10
       nb_As -= 1


   return result
"""
creer un paquet de carte de type list[tuple[str, str]]
"""


def create_cards(n):
  cards = []
  for _ in range(n):
      for c in couleur:
          for f in figure:
              cards.append((c, f))
  shuffle(cards)
  return cards


"""
distribue les cartes pour le joueur
"""
def distribute(player, cards):


   for _ in range(2):
       c = cards.pop()
       player[2].append(c)
 
"""
joue le tour de tout les joueur 1 a 1 si ils veulent tirer ou rester et calcul la mise des joueurs
"""
def jouer_player(player, dealer, cards):
   mise = int(input("Vous misez combien?"))
   if mise > player[1]:
       print("Veuillez mettre un montant qui est dans vos moyens")
       mise = int(input("Vous misez combien?"))
   player[3] = mise
   tirer_ou_rester = 't'
   while tirer_ou_rester == 't' and total_valeur(player[2]) <= 21:
       print("La somme de tes cartes est:", total_valeur(player[2]))
       print("Tes cartes sont:", player[2])
       print("La carte du dealer est:", dealer[0])
       tirer_ou_rester = input("souhaitez vous 't'irer une carte ou ['r'ester] ?")
       if tirer_ou_rester == 'r':
           break
       elif tirer_ou_rester == 't':
           c = cards.pop()
           player[2].append(c)
           print("Tes cartes sont:", player[2], "total: ", total_valeur(player[2]))
"""
joue le tour du dealeur
"""
def jouer_dealer(dealer, cards):
   if total_valeur(dealer) < 17:
       c = cards.pop()
       dealer.append(c)
   elif total_valeur(dealer) == 21:
       print("Le dealer à gagné")




"""
calcule qui gagne
"""
def manage_win(player, dealer):
   mise = player[3]
   if total_valeur(player[2]) > 21:
       player[1] -= mise
       print(player[0]) #, ", Tes cartes sont:", player[2]
       print("Vous avez bust! Les cartes du dealer étaient:", dealer)
       print(". Et la somme de la valeur de ses cartes étaient:", total_valeur(dealer))
       print("La somme de tes cartes est:", total_valeur(player[2]))
       print("vous avez maintenant : ",player[1],"$", player[0])
  
   elif total_valeur(player[2]) == 21 and len(player[2]) == 2:
       player[1] += mise*1.5
       print(player[0])
       print("vous avez fait Blackjack!")
       print(". Et la somme de la valeur de ses cartes étaient:", total_valeur(dealer))
       print("La somme de tes cartes est:", total_valeur(player[2]))
       print("vous avez maintenant : ",player[1],"$", player[0])
  
   elif total_valeur(player[2]) > total_valeur(dealer):
       player[1] += mise
       print(player[0])
       print("vous avez gagné!")
       print(". Et la somme de la valeur de ses cartes étaient:", total_valeur(dealer))
       print("La somme de tes cartes est:", total_valeur(player[2]))
       print("vous avez maintenant : ",player[1],"$", player[0])
   else:
       player[1] -= mise
       print(player[0])
       print("vous avez perdu! Les cartes du dealer étaient:", dealer)
       print(". Et la somme de la valeur de ses cartes étaient:", total_valeur(dealer))
       print("La somme de tes cartes est:", total_valeur(player[2]))
       print("vous avez maintenant : ",player[1],"$", player[0])


"""
fonction qui permet de lancer le jeu
"""




def main(names):
   players = []
   for name in names:
           player = [name, int(input("Combien voulez-vous mettre pour le jeu?")), [], 10]
           players.append(player)
   rejouer = "oui"
   while rejouer == "oui":
       cards = create_cards(4)
       dealer = []
       for player in players:
           player[2] = []
       for _ in range(2):
           c = cards.pop()
           dealer.append(c)


       for player in players:
           distribute(player, cards)
           print("Au tour de ", player[0])
           jouer_player(player, dealer, cards)


       jouer_dealer(dealer, cards)
       for player in players:
           manage_win(player, dealer)
       rejouer = input("voulez vous rejouer, 'oui'/'non'")
"""
fonction qui permet de choisir le nombre et noms des joueurs
"""


def joueurs(nb_joueurs):
   names = []
   for i in range(nb_joueurs):
       nom_joueur = str(input("Quel est le nom d'un joueur"))
       names.append(nom_joueur)
   return names


nb_joueurs = int(input("Combien de joueurs êtes-vous ? "))


names = joueurs(nb_joueurs)


main(names)




