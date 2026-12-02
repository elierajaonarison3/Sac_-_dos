<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** … (5 étudiants au plus) · **Mention et niveau :** …

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| RAJAONARISON ELIE ROMUALD | @elierajaonarison3 |
| HAJATIANA IARMANE | @Hajatiana-Iar |
| … | @… |

| | |
|---|---|
| **Dépôt** | https://github.com/elierajaonarison3/Sac_-_dos |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui / Non |
| **Date du dernier commit** |  |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python 3.10.6 |
| **Bibliothèques utilisées** (et pourquoi) | `math` : fonction `exp` pour le softmax. `random` : générateur pseudo-aléatoire `random.Random(graine)` pour des tirages reproductibles. `csv` : écriture du fichier de mesures. `matplotlib` : tracé de la courbe du taux de succès en fonction de T (seule bibliothèque à installer, `pip install matplotlib`). |
| **Générateur pseudo-aléatoire** | … (lequel, comment il est initialisé) |
| **Graines** | 101, 202, 303 |
| **Tentatives par graine et par réglage** | 300 (soit 900 au total par réglage) |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
pip install matplotlib
python3 main.py
```

Organisation du dépôt (un mot par fichier ou dossier) :

```
fonction.py                 toutes les fonctions (validation, tirage, tentative, solveur, proba exacte, mesures)
main.py                     programme principal : instances, affichages, CSV, courbe
mesures_compromis10.csv     mesures de la Q7 (produit par main.py)
courbe_temperature.png      courbe de la Q8 (produite par main.py)
README.md                   ce compte rendu
```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

`mesures_compromis10.csv` contient une ligne par réglage et par graine (7 réglages × 3 graines = 21 lignes), avec 5 colonnes :
- `reglage` : nom du réglage (`uniforme`, `glouton_densite`, `softmax_T=0.05`, etc.)
- `temperature` : valeur de T (0 pour le glouton, vide pour l'uniforme)
- `graine` : graine du générateur (101, 202 ou 303)
- `succes` : nombre de tentatives réussies avec cette graine
- `tentatives` : nombre de tentatives avec cette graine (300)

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | … | … | … |
| (1, 0, 0) | {A} | … | … | … |
| (0, 1, 1) | {B, C} | … | … | … |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

…

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin : …
- Ce que vérifie notre fonction de validation, dans quel ordre : …
- Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête : …

### Premier contrôle

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| `cours_3` | 101 | … | … | … |
| `cours_3` | 202 | … | … | … |
| `cours_3` | 303 | … | … | … |
| **Total** | | … | … | … |

Écart entre notre prédiction et notre mesure, et explication :

…

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :

…

**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

…

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- Premier choix du glouton par valeur : … ; conséquence sur le remplissage : …
- Premier choix du glouton par densité : … ; conséquence sur le remplissage : …

### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

…

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---|---|---|---|
| A | … | … | … | … |
| B | … | … | … | … |
| C | … | … | … | … |

Somme des probabilités : … · Objet tiré pour u = 0,60 : …

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

| Objet | Probabilité attendue | Fréquence observée |
|---|---|---|
| A | … | … |
| B | … | … |
| C | … | … |

Mesures sur `qualite_6` (scores normalisés) :

| Politique | Succès / tentatives | Taux |
|---|---|---|
| Uniforme | … | … |
| Glouton par valeur | … | … |
| Glouton par densité | … | … |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

…

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

…

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | … | … |
| Glouton par densité (T = 0) | … | … |
| T = 0,05 | … | … |
| T = 0,15 | … | … |
| T = 0,30 | … | … |
| T = 0,70 | … | … |
| T = 2 | … | … |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](chemin/vers/notre_courbe.png)

**Meilleur réglage essayé :** …

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

…

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : …

1. Deux cibles sur la même instance : …
2. Les trois tailles à fraction d'optimum fixée : …
3. Comparaison des deux familles : …
4. Effet de la taille, conclusion : …
5. Comment interpréter un taux mesuré de 0 % : …

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

…

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

…

---

## 7. Transparence sur l'usage de l'IA

> Le
s outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [✅️] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| Romuald| claude(sonnet 5.5) |coder | fichiers |
| Hajatiana| claude(sonnet 5.5) | comprendre, concevoir, coder, déboguer | fichiers, fonctions, questions |

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. faire en code python avec explication(Romuald)
2. hajatiana(Expliquer l'algorithme du sac à dos. 
Comment coder sac à dos en python)

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| … | oui | … | … |

### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

Tests(il n'y en a pas eu)

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| Romuald | fonction * |
| Hajatiana | main |
| … | … |

---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

…

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| … | … |
| … | … |
| … | … |
