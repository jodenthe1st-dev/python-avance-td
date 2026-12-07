from td1.etudiant import Etudiant


class Enseignant:
    def __init__(self, nom):
        self.nom = nom


class Cours:
    def __init__(self, titre, enseignant):
        self.titre = titre
        self.enseignant = enseignant
        self.etudiants = []

    def inscrire(self, etudiant):
        if all(inscrit.matricule != etudiant.matricule for inscrit in self.etudiants):
            self.etudiants.append(etudiant)


class Departement:
    def __init__(self, nom):
        self.nom = nom
        self.cours = []

    def ajouter_cours(self, cours):
        self.cours.append(cours)


class Universite:
    def __init__(self, nom):
        self.nom = nom
        self.departements = []

    def ajouter_departement(self, departement):
        self.departements.append(departement)


if __name__ == "__main__":
    universite = Universite("Université de démonstration")
    departement = Departement("Informatique")
    universite.ajouter_departement(departement)
    cours = Cours("Python avancé", Enseignant("Mme Diallo"))
    departement.ajouter_cours(cours)
    cours.inscrire(Etudiant("ET001", "Moreau", "Alice", "Informatique"))

    print(universite.nom)
    for departement in universite.departements:
        for cours in departement.cours:
            print(f"{departement.nom} — {cours.titre} — {cours.enseignant.nom}")
            for etudiant in cours.etudiants:
                print(f"  {etudiant.matricule} : {etudiant.prenom} {etudiant.nom}")
