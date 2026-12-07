class CompteBancaire:
    def __init__(self, titulaire):
        self.titulaire = titulaire
        self.__solde = 0

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self.__solde += montant

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        if montant > self.__solde:
            return False
        self.__solde -= montant
        return True

    def consulter_solde(self):
        return self.__solde


if __name__ == "__main__":
    compte = CompteBancaire("Alice")
    compte.deposer(10000)
    print("Retrait de 2000 :", compte.retirer(2000))
    print("Retrait de 9000 :", compte.retirer(9000))
    print("Solde :", compte.consulter_solde(), "FCFA")
