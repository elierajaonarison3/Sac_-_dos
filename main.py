import math
import random
import csv

from fonction import *
import matplotlib
import matplotlib.pyplot as plt
from fonction import proba_exacte

GRAINES = [101, 202, 303]
TENTATIVES = 300

COURS_3 = [(4, 7), (3, 5), (3, 5)]
COMPROMIS_10 = COURS_3 + [(3, 1)] * 7
QUALITE_6 = [(9, 19), (2, 5), (2, 5), (2, 5), (2, 5), (2, 5)]


if __name__ == "__main__":
    print("== Q1 cours_3 (K=6, V=10) ==")
    essais = [("{A,B}", [0, 1]), ("{A}", [0]), ("{B,C}", [1, 2])]
    for nom, indices in essais:
        w = 0
        v = 0
        for i in indices:
            w = w + COURS_3[i][0]
            v = v + COURS_3[i][1]
        print(nom, "poids", w, "valeur", v, "->", valider(COURS_3, 6, 10, indices))
    print("proba exacte uniforme =", proba_exacte(COURS_3, 6, 10, None, 0))


    print("\n== Premier controle : uniforme sur cours_3 ==")
    taux, lignes = mesurer(COURS_3, 6, 10, None, 0)
    print("taux =", round(taux, 4), lignes)
    print("budget=20 sur cours_3      :", solveur(COURS_3, 6, 10, None, 0, 20, random.Random(101)))
    print("budget=20 sur impossible_3 :", solveur(COURS_3, 6, 11, None, 0, 20, random.Random(101)))


    print("\n== Q5 cours_3, densites brutes, T=0.10 ==")
    q = qualites(COURS_3, "densite")
    p = distribution([0, 1, 2], q, 0.10)
    print("P =", [round(x, 4) for x in p], "somme =", round(sum(p), 6))
    cumul = 0
    for i in range(3):
        cumul = cumul + p[i]
        print("cumul", "ABC"[i], round(cumul, 4))

    cumul = 0
    for i in range(3):
        cumul = cumul + p[i]
        if cumul > 0.60:
            print("u=0.60 ->", "ABC"[i])
            break

    
    print("\n== Q6 frequences observees (200000 tirages) ==")
    rng = random.Random(101)
    N = 200000
    compteur = [0, 0, 0]
    for essai in range(N):
        j = choisir([0, 1, 2], q, 0.10, rng)
        compteur[j] = compteur[j] + 1
    observe = []
    for c in compteur:
        observe.append(round(c / N, 4))
    theorique = []
    for x in p:
        theorique.append(round(x, 4))
    print("observe =", observe, " theorique =", theorique)

    print("\n== Q6 qualite_6 ==")
    qv = qualites(QUALITE_6, "valeur")
    qd = qualites(QUALITE_6, "densite")
    print("1er choix glouton valeur  : objet", qv.index(max(qv)))
    print("1er choix glouton densite : objet", qd.index(max(qd)))
    reglages = [("uniforme", None), ("glouton valeur", qv), ("glouton densite", qd)]
    for nom, qq in reglages:
        mesure, _ = mesurer(QUALITE_6, 10, 25, qq, 0)
        exact = proba_exacte(QUALITE_6, 10, 25, qq, 0)
        print(nom, "mesure =", round(mesure, 4), "exact =", round(exact, 4))

    
    print("\n== Q7/Q8 compromis_10 ==")
    qn = normaliser(qualites(COMPROMIS_10, "densite"))
    TEMPERATURES = [0.05, 0.15, 0.30, 0.70, 2]
    reglages = [("uniforme", None, 0), ("glouton_densite", qn, 0)]
    for T in TEMPERATURES:
        reglages.append(("softmax_T=" + str(T), qn, T))

    resultats = {}
    fichier = open("mesures_compromis10.csv", "w", newline="")
    ecrivain = csv.writer(fichier)
    ecrivain.writerow(["reglage", "temperature", "graine", "succes", "tentatives"])
    for nom, qq, T in reglages:
        taux, lignes = mesurer(COMPROMIS_10, 6, 10, qq, T)
        for graine, succes, n in lignes:
            if qq is None:
                temp = ""
            else:
                temp = T
            ecrivain.writerow([nom, temp, graine, succes, n])
        exact = proba_exacte(COMPROMIS_10, 6, 10, qq, T)
        resultats[nom] = taux
        print(nom, "taux =", round(taux, 4), "exact =", round(exact, 4))
    fichier.close()

    
    matplotlib.use("Agg")
    

    ys = []
    for T in TEMPERATURES:
        ys.append(resultats["softmax_T=" + str(T)])
    plt.figure(figsize=(7, 4.5))
    plt.plot(TEMPERATURES, ys, "o-", label="softmax")
    plt.axhline(resultats["uniforme"], color="gray", ls="--", label="uniforme")
    plt.axhline(resultats["glouton_densite"], color="red", ls=":", label="glouton (T=0)")
    plt.xscale("log")
    plt.xlabel("temperature T")
    plt.ylabel("taux de succes")
    plt.title("compromis_10 : 3 graines x 300 tentatives")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("courbe_temperature.png", dpi=150)
    print("meilleur softmax essaye : T =", TEMPERATURES[ys.index(max(ys))])