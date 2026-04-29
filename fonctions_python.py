import math
import re

# --- FONCTIONS ---

def calculer_moyenne(liste):
    """Calcule la moyenne d'une liste de nombres."""
    return sum(liste) / len(liste) if liste else 0

def verifier_palindrome(chaine):
    """Vérifie si un mot est un palindrome."""
    s = str(chaine).lower().replace(" ", "")
    return s == s[::-1]

def nettoyer_texte(texte):
    """Supprime les caractères spéciaux et les espaces superflus."""
    return re.sub(r'[^a-zA-Z0-9\s]', '', texte).strip()

def est_pair(n):
    """Retourne True si le nombre est pair."""
    return n % 2 == 0

def convertir_celsius_en_fahrenheit(c):
    """Convertit une température Celsius en Fahrenheit."""
    return (c * 9/5) + 32

def trouver_max(liste):
    """Trouve la valeur maximale sans utiliser max()."""
    if not liste: return None
    maximum = liste[0]
    for x in liste:
        if x > maximum: maximum = x
    return maximum

def compter_mots(phrase):
    """Compte le nombre de mots dans une phrase."""
    return len(phrase.split())

def generer_liste_carres(n):
    """Génère une liste des carrés de 1 à n."""
    return [i**2 for i in range(1, n + 1)]

def filtrer_positifs(liste):
    """Retourne uniquement les nombres positifs d'une liste."""
    return [x for x in liste if x > 0]

def inverser_chaine(s):
    """Inverse l'ordre des caractères d'une chaîne."""
    return s[::-1]

# --- TESTS UNITAIRES ---

def executer_tests():
    print("Démarrage des tests...")
    assert calculer_moyenne([10, 20, 30]) == 20
    assert verifier_palindrome("Radar") == True
    assert nettoyer_texte("Hello @World!") == "Hello World"
    assert est_pair(4) == True
    assert convertir_celsius_en_fahrenheit(0) == 32
    assert trouver_max([1, 5, 3]) == 5
    assert compter_mots("Ceci est un test") == 4
    assert generer_liste_carres(3) == [1, 4, 9]
    assert filtrer_positifs([-1, 2, -5, 10]) == [2, 10]
    assert inverser_chaine("Python") == "nohtyP"
    print("Tous les tests ont réussi !")

if __name__ == "__main__":
    executer_tests()