from employes import Employe, Manager, Developpeur
from bibliotheque import Livre, Magazine

print("=== Exercice 1 : Employés ===")
e = Employe("Alice", 2000)
m = Manager("Bob", 2500, 800)
d = Developpeur("Charlie", 2200, "Python")

for personne in [e, m, d]:
    print(personne)

print("\n=== Exercice 2 : Bibliothèque ===")
docs = [
    Livre("1984", 1949, "George Orwell"),
    Magazine("Science & Vie", 2023, 456),
    Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")
]

for doc in docs:
    doc.afficher()
