class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def calculer_salaire(self):
        return self.salaire_base


class Developpeur(Employe):
    def __init__(self, nom, salaire_base, prime_projet):
        super().__init__(nom, salaire_base)
        self.prime_projet = prime_projet

    def calculer_salaire(self):
        return super().calculer_salaire() + self.prime_projet


class DataAnalyst(Employe):
    def __init__(self, nom, salaire_base, rapports, prime_par_rapport):
        super().__init__(nom, salaire_base)
        self.rapports = rapports
        self.prime_par_rapport = prime_par_rapport

    def calculer_salaire(self):
        return super().calculer_salaire() + self.rapports * self.prime_par_rapport


if __name__ == "__main__":
    equipe = [
        Employe("Alice", 200000),
        Developpeur("Karim", 250000, 30000),
        DataAnalyst("Nadia", 240000, 4, 5000),
    ]
    for employe in equipe:
        print(employe.nom, employe.calculer_salaire(), "FCFA")
