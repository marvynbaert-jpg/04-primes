"""Vérification des nombres premiers.

Contient la fonction `isprime(p)` qui retourne True si `p` est premier,
et un `main()` qui affiche les premiers < 100.
"""

from math import isqrt


def isprime(p: int) -> bool:
    """Retourne True si `p` est un nombre premier, False sinon.

    Paramètres
    ----------
    p : int
        L'entier à tester.

    Retour
    ------
    bool
        True si premier sinon False.
    """
    # Cas triviaux
    if p < 2:
        return False
    if p in (2, 3):
        return True
    if p % 2 == 0:
        return False

    limit = isqrt(p)
    # tester les diviseurs impairs jusqu'à la racine incluse
    for k in range(3, limit + 1, 2):
        if p % k == 0:
            return False
    return True


#### Fonction principale


def main():
    """Affiche les nombres premiers strictement inférieurs à 100.

    Utilise la fonction `isprime` pour déterminer la primalité.
    """

    primes = [str(n) for n in range(100) if isprime(n)]
    print(", ".join(primes) + ("," if primes else ""))


if __name__ == "__main__":
    main()
