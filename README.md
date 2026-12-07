# Python avancé

## TD 1 — Gestion des étudiants

La classe `Etudiant` conserve les informations et les notes d'un étudiant.
Elle permet d'afficher ces informations, d'ajouter des notes, de calculer la
moyenne arithmétique et de vérifier l'admission.

Depuis la racine du projet, lance la démonstration avec Python 3.

```bash
python3 td1/etudiant.py
```

Les conventions retenues sont des notes sur 20 et une admission à partir
de 10/20. Un étudiant sans note a une moyenne indéfinie (`None`) et
`est_admis()` renvoie `False`.

## Autres TD

Depuis la racine du projet.

| Travail | Commande | Démonstration |
| --- | --- | --- |
| TD 2 · Gestion bancaire | `python3 -m td2.compte_bancaire` | Dépôt, retrait, refus si solde insuffisant et solde encapsulé |
| TD 3 · Héritage et polymorphisme | `python3 -m td3.employe` | Même appel `calculer_salaire()` pour trois types d'employés |
| TD 4 · Gestion universitaire | `python3 -m td4.universite` | Une université contient des départements, qui proposent des cours avec un enseignant et des étudiants |

Pour le TD 3, les formules de démonstration sont un salaire de base, une
prime de projet pour le développeur et une prime par rapport pour l'analyste.

## Projet final · Performances académiques

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m projet_final.analyse
```

La démo inscrit des étudiants, ajoute des matières et des notes, et calcule
les moyennes. Chaque matière notée pèse autant dans la moyenne générale.
L'admission commence à 10/20. Pandas produit les statistiques et exporte
`rapports/resultats.csv`. Matplotlib génère `rapports/moyennes.png`.
