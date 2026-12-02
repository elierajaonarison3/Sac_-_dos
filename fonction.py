import math
import random
import csv

GRAINES = [101, 202, 303]
TENTATIVES = 300 


COURS_3 = [(4, 7), (3, 5), (3, 5)]
COMPROMIS_10 = COURS_3 + [(3, 1)] * 7
QUALITE_6 = [(9, 19), (2, 5), (2, 5), (2, 5), (2, 5), (2, 5)]


def valider(objets, K, V, indices):
    n = len(objets)
    poids = 0
    valeur = 0
    deja_vus = []
    for i in indices:
        if not isinstance(i, int):
            return False
        if i < 0 or i >= n:
            return False
        if i in deja_vus:
            return False
        deja_vus.append(i)
        poids = poids + objets[i][0]
        valeur = valeur + objets[i][1]
    return poids <= K and valeur >= V



def qualites(objets, critere):
    resultat = []
    for poids, valeur in objets:
        if critere == "valeur":
            resultat.append(float(valeur))
        else:  
            resultat.append(valeur / poids)
    return resultat


def normaliser(q):
    mini = min(q)
    maxi = max(q)
    resultat = []
    for x in q:
        if maxi == mini:
            resultat.append(1.0)
        else:
            resultat.append((x - mini) / (maxi - mini))
    return resultat


def distribution(candidats, q, T):
    nb = len(candidats)
    if q is None:
        return [1 / nb] * nb

    meilleur = max([q[j] for j in candidats])

    if T == 0:
        ex_aequo = 0
        for j in candidats:
            if q[j] == meilleur:
                ex_aequo = ex_aequo + 1
        probas = []
        for j in candidats:
            if q[j] == meilleur:
                probas.append(1 / ex_aequo)
            else:
                probas.append(0.0)
        return probas

    poids = []
    for j in candidats:
        poids.append(math.exp((q[j] - meilleur) / T))
    total = sum(poids)
    probas = []
    for p in poids:
        probas.append(p / total)
    return probas


def choisir(candidats, q, T, rng):
    probas = distribution(candidats, q, T)
    u = rng.random()
    cumul = 0.0
    for i in range(len(candidats)):
        cumul = cumul + probas[i]
        if cumul > u:
            return candidats[i]
    return candidats[-1]


def tentative(objets, K, V, q, T, rng):
    pris = []
    poids = 0
    valeur = 0
    while True:
        if valeur >= V:
            if valider(objets, K, V, pris):
                return pris
            return None
        candidats = []
        for j in range(len(objets)):
            if j not in pris and poids + objets[j][0] <= K:
                candidats.append(j)
        if len(candidats) == 0:
            return None
        j = choisir(candidats, q, T, rng)
        pris.append(j)
        poids = poids + objets[j][0]
        valeur = valeur + objets[j][1]


def solveur(objets, K, V, q, T, budget, rng):
    for essai in range(budget):
        resultat = tentative(objets, K, V, q, T, rng)
        if resultat is not None:
            return "OUI", resultat
    return "INCONNU", None


def proba_exacte(objets, K, V, q, T, pris=[]):
    poids = 0
    valeur = 0
    for i in pris:
        poids = poids + objets[i][0]
        valeur = valeur + objets[i][1]
    if valeur >= V:
        return 1.0
    candidats = []
    for j in range(len(objets)):
        if j not in pris and poids + objets[j][0] <= K:
            candidats.append(j)
    if len(candidats) == 0:
        return 0.0
    probas = distribution(candidats, q, T)
    total = 0.0
    for i in range(len(candidats)):
        if probas[i] > 0:
            suite = pris + [candidats[i]]
            total = total + probas[i] * proba_exacte(objets, K, V, q, T, suite)
    return total


def mesurer(objets, K, V, q, T):
    lignes = []
    total_succes = 0
    for graine in GRAINES:
        rng = random.Random(graine)
        succes = 0
        for essai in range(TENTATIVES):
            if tentative(objets, K, V, q, T, rng) is not None:
                succes = succes + 1
        lignes.append((graine, succes, TENTATIVES))
        total_succes = total_succes + succes
    taux = total_succes / (TENTATIVES * len(GRAINES))
    return taux, lignes