from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from td1.etudiant import Etudiant


class Promotion:
    def __init__(self, nom):
        self.nom = nom
        self.etudiants = {}
        self.matieres = set()
        self.notes = {}

    def inscrire(self, etudiant):
        matricule = etudiant.matricule
        if matricule in self.etudiants:
            raise ValueError("Ce matricule est déjà inscrit.")
        self.etudiants[matricule] = etudiant
        self.notes[matricule] = {}

    def ajouter_matiere(self, matiere):
        self.matieres.add(matiere)

    def noter(self, matricule, matiere, note):
        if matiere not in self.matieres:
            raise ValueError("Matière inconnue.")
        self.etudiants[matricule].ajouter_note(note)
        self.notes[matricule].setdefault(matiere, []).append(note)

    def rapport(self):
        lignes = []
        for matricule, etudiant in self.etudiants.items():
            par_matiere = self.notes[matricule]
            moyennes = {
                f"Note moyenne - {matiere}": sum(notes) / len(notes)
                for matiere, notes in par_matiere.items()
            }
            valeurs = list(moyennes.values())
            moyenne = sum(valeurs) / len(valeurs) if valeurs else None
            decision = "Sans note"
            if moyenne is not None:
                decision = "Admis" if moyenne >= 10 else "Non admis"
            lignes.append({
                "Matricule": matricule,
                "Nom": etudiant.nom,
                "Prénom": etudiant.prenom,
                **moyennes,
                "Moyenne": moyenne,
                "Décision": decision,
            })
        colonnes = ["Matricule", "Nom", "Prénom"]
        colonnes += [f"Note moyenne - {m}" for m in sorted(self.matieres)]
        return pd.DataFrame(lignes, columns=[*colonnes, "Moyenne", "Décision"])

    def exporter(self, dossier):
        dossier = Path(dossier)
        dossier.mkdir(parents=True, exist_ok=True)
        rapport = self.rapport()
        rapport.to_csv(dossier / "resultats.csv", index=False, float_format="%.2f")
        moyennes = rapport.dropna(subset=["Moyenne"])
        if not moyennes.empty:
            graphique = moyennes.plot.bar(x="Matricule", y="Moyenne", legend=False)
            graphique.set(title=self.nom, ylabel="Moyenne sur 20", ylim=(0, 20))
            graphique.figure.tight_layout()
            graphique.figure.savefig(dossier / "moyennes.png")
            plt.close(graphique.figure)
        return rapport


if __name__ == "__main__":
    promotion = Promotion("Python avancé")
    promotion.ajouter_matiere("Python")
    promotion.ajouter_matiere("Statistiques")
    for matricule, nom, prenom, python, stats in [
        ("ET001", "Moreau", "Alice", 16, 14),
        ("ET002", "Diallo", "Karim", 8, 10),
    ]:
        promotion.inscrire(Etudiant(matricule, nom, prenom, "Informatique"))
        promotion.noter(matricule, "Python", python)
        promotion.noter(matricule, "Statistiques", stats)
    rapport = promotion.exporter("rapports")
    print(rapport.to_string(index=False))
    print(rapport["Moyenne"].describe().to_string())
    print("Rapport CSV et graphique dans rapports/")
