import tkinter as tk
from tkinter import messagebox
import random

# Fonction pour activer le neurone
def activation(neurone, entree):
    # Calculer la somme pondérée des entrées
    p1, p2, p3 = neurone
    r, v, b = entree
    somme = p1 * r + p2 * v + p3 * b
    # Retourne 1 si la somme est >= 1, sinon 0
    return 1 if somme >= 1 else 0

# Fonction pour apprendre avec les parametres comme entrée et d'un objectif
def apprentissage(neurone, entree, objectif, epsilon=0.2):
    p1, p2, p3 = neurone
    r, v, b = entree
    sortie = activation(neurone, entree)

    if objectif == 1 and sortie == 0:
        p1 += epsilon * r
        p2 += epsilon * v
        p3 += epsilon * b
    elif objectif == 0 and sortie == 1:
        p1 -= epsilon * r
        p2 -= epsilon * v
        p3 -= epsilon * b

    return [p1, p2, p3]

# Initialisation du neurone
neurone = [1, 1, 1]
epsilon = 0.2

# Fonction pour mettre à jour l'état du neurone après apprentissage
def entrainer(entree, objectif):
    global neurone
    neurone = apprentissage(neurone, entree, objectif)
    Etat_neurone()

# Fonction pour afficher l'état du neurone
def Etat_neurone():
    etat_neurone_label.config(text=f"État du neurone: {neurone}")

# Fonction pour generer une couleur aléatoire et mettre à jour l'interface
def couleur_aleatoire():
    r, v, b = random.random(), random.random(), random.random()
    entree = [r, v, b]
    hex = f'#{int(r*255):02x}{int(v*255):02x}{int(b*255):02x}'
    couleur_label.config(bg=hex, text=f"Couleur: RVB({int(r*255)}, {int(v*255)}, {int(b*255)})")

    global entree_actuelle
    entree_actuelle = entree

# Fonction pour determiner si la couleur est rouge ou pas rouge
def rouge():
    entrainer(entree_actuelle, 1)
    couleur_aleatoire()

def pas_rouge():
    entrainer(entree_actuelle, 0)
    couleur_aleatoire()

# Fonction pour tester le neurone avec plusieurs couleurs aléatoires
def tester_neurone_multiple():
    fenetre_test = tk.Toplevel(root)
    fenetre_test.title("Résultats des tests")
    fenetre_test.geometry("400x300")

    # Générer et tester plusieurs couleurs aléatoires
    for i in range(5):  # Nombre de couleurs lors de chaque test
        r, v, b = random.random(), random.random(), random.random()
        entree = [r, v, b]
        sortie = activation(neurone, entree)
        hex = f'#{int(r*255):02x}{int(v*255):02x}{int(b*255):02x}'

        # Afficher la couleur et le résultat
        frame = tk.Frame(fenetre_test)
        frame.pack(pady=5)

        couleur_test_label = tk.Label(frame, bg=hex, width=10, height=2)
        couleur_test_label.pack(side=tk.LEFT, padx=5)

        resultat_label = tk.Label(frame, text=f"RGB({int(r*255)}, {int(v*255)}, {int(b*255)}) est {'rouge' if sortie == 1 else 'pas rouge'}")
        resultat_label.pack(side=tk.LEFT, padx=5)

# Création de l'interface graphique en donnant un titre
root = tk.Tk()
root.title("Cette couleur est-elle rouge ?")

# Label pour afficher la couleur/ boutons
couleur_label = tk.Label(root, text="Couleur: ", width=20, height=5)
couleur_label.pack(pady=10)

frame_boutons = tk.Frame(root)
frame_boutons.pack(pady=10)
Testrouge = tk.Button(frame_boutons, text="Cette couleur est rouge", command=rouge)
Testrouge.pack(side=tk.LEFT, padx=5)

TestNonrouge = tk.Button(frame_boutons, text="Cette couleur n'est pas rouge", command=pas_rouge)
TestNonrouge.pack(side=tk.LEFT, padx=5)

# Bouton pour tester le neurone avec plusieurs couleurs
Tester = tk.Button(frame_boutons, text="Tester le neurone", command=tester_neurone_multiple)
Tester.pack(side=tk.LEFT, padx=5)

# Affiche de l'état du neurone
etat_neurone_label = tk.Label(root, text="État du neurone: [1, 1, 1]")
etat_neurone_label.pack(pady=10)

entree_actuelle = None
couleur_aleatoire()

root.mainloop()
