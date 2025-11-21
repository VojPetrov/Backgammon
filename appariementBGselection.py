import random as rd

def berger(n):
    """ n est le nombre de joueurs, supposé pair
    la sortie est une liste de listes de listes
    chaque sous-sous-liste représente une rencontre
    chaque sous-liste représente une ronde """
    assert n % 2 == 0
    sortie = []
    for ronde in range(1, n):
        if ronde % 2 == 0: # aux rondes paires la table 1 joue n vs (n+ronde)//2
            pivot = (n + ronde)// 2
            tirage = [[n, pivot]]
        else : # aux rondes impaires la table 1 joue ronde//2 + 1 vs n 
            pivot = ronde // 2 + 1
            tirage = [[pivot, n]]
        upper = pivot + 1
        lower = pivot - 1
        while upper < n and lower > 0: # Premiere phase de remplissage
            tirage.append([upper, lower])
            upper += 1
            lower -= 1
        if ronde < n - 1: # Deuxième phase de remplissage
            if lower == 0:
                lower, upper = upper, n - 1
            else :
                lower, upper = 1, lower
            while lower < upper:
                tirage.append([lower,upper]) 
                lower += 1
                upper -= 1
        sortie.append(tirage)
    return sortie

def apparie(liste, p): 
    """ liste est la liste des joueurs
    p est le nombre de rondes souhaité
    la sortie est une liste de rondes
    chaque ronde est une liste de rencontres
    une rencontre est une liste contenant deux noms"""
    n = len(liste)
    flag_bye = False
    rd.shuffle(liste) # on touille la liste des joueurs
    if n % 2 == 1:
        flag_bye = True
        liste.append("BYE") # temporairement on revient au cas pair
        n += 1
    assert p < n # il y a moins de rondes que de joueurs
    pairings = berger(n)[:p] # les p premières rondes du berger
    for ronde in range(p):
        for rencontre in range(n // 2):
            pairings[ronde][rencontre][0] = joueurs[pairings[ronde][rencontre][0] - 1]
            pairings[ronde][rencontre][1] = joueurs[pairings[ronde][rencontre][1] - 1]
    if flag_bye:
        byees = []
        for ronde in range(p):
            clashe = pairings[ronde][0]
            if clashe[0] == "BYE":
                byees.append(clashe[1])
            else:
                byees.append(clashe[0])
            pairings[ronde].pop(0)
        compatible = False
        dico_joue = dict() # on crée une hash des matchs impossibles
        for joueur in byees:
            dico_joue[joueur] = []
        for ronde in range(p):
            for rencontre in range(len(pairings[ronde])):
                j1, j2 = pairings[ronde][rencontre]
                if j1 in byees and j2 in byees:
                    dico_joue[j1].append(j2)
                    dico_joue[j2].append(j1)
        while not compatible: #hack degeulasse mais qui marche en pratique
            rd.shuffle(byees) # on tire au sort une permatution des byees
            extra_round = [] # on construit une liste de matchs entre eux
            for k in range(len(byees)//2):
                extra_round.append([byees[2 * k], byees[2 * k + 1]])
            compatible = True # on verifie qu'elle est compatible, sinon on retire
            for rencontre in range(len(extra_round)):
                j1, j2 = extra_round[rencontre]
                compatible = compatible and j1 not in dico_joue[j1]
        pairings.append(extra_round) #on rajoute une ronde ficitive avec les byees
    return pairings

joueurs = ["Tristan", "Eric", "Tom", "Voj", "Margaux", "Coraline", "Bru", "Chris", "Nina"]
n_rondes = 6
appariement = apparie(joueurs, n_rondes)
output = ""
for k in range(len(appariement)):
    if k < len(appariement) - 1:
        output += "\n" + "Ronde " + str(k + 1) + " :\n"
    else:
        output += "\n" + "Ronde de parité :\n"
    for match in appariement[k]:
        output += match[0] + " - " + match[1] + "\n"
f = open('appariements.txt', 'w')
f.write(output)
f.close()