class Etudiant:
    def __init__(self, matricule, nom, prenom, filiere):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.filiere = filiere
        self.notes = []

    def afficher_informations(self):
        print(f"Matricule : {self.matricule}")
        print(f"Nom : {self.nom}")
        print(f"Prénom : {self.prenom}")
        print(f"Filière : {self.filiere}")
        print(f"Notes : {self.notes}")

    def ajouter_note(self, note):
        if not 0 <= note <= 20:
            raise ValueError("La note doit être comprise entre 0 et 20.")
        self.notes.append(note)

    def calculer_moyenne(self):
        if not self.notes:
            return None
        return sum(self.notes) / len(self.notes)

    def est_admis(self):
        moyenne = self.calculer_moyenne()
        return moyenne is not None and moyenne >= 10


if __name__ == "__main__":
    etudiant = Etudiant("ET001", "Moreau", "Alice", "Informatique")
    etudiant.ajouter_note(12)
    etudiant.ajouter_note(15)
    etudiant.ajouter_note(9)

    etudiant.afficher_informations()
    print(f"Moyenne : {etudiant.calculer_moyenne():.2f}/20")
    print("Admis" if etudiant.est_admis() else "Non admis")
