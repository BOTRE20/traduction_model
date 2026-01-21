# IMPORTATIONS

from deep_translator import GoogleTranslator

# CONSTANTES

LANGUE_SOURCE = "ee"   # Code ISO pour l'éwé
LANGUE_CIBLE = "fr"   # Code ISO pour le français

# FONCTION DE CREATION DU TRADUCTEUR


def creer_traducteur(langue_source: str, langue_cible: str) -> GoogleTranslator:
    """
    Crée et retourne un objet traducteur GoogleTranslator
    """
    traducteur = GoogleTranslator(
        source=langue_source,
        target=langue_cible
    )
    return traducteur

# FONCTION DE TRADUCTION


def traduire_ewe_vers_fr(texte_ewe: str) -> str:
    """
    Traduit un texte écrit en langue éwé vers la langue française.

    :param texte_ewe: Texte en langue éwé
    :return: Texte traduit en français
    """

    # Initialisation de la variable résultat
    traduction_francaise = ""

    try:
        # Création du traducteur
        traducteur = creer_traducteur(
            langue_source=LANGUE_SOURCE,
            langue_cible=LANGUE_CIBLE
        )

        # Traduction du texte
        traduction_francaise = traducteur.translate(texte_ewe)

    except Exception as erreur:
        # Gestion des erreurs
        print("Une erreur est survenue lors de la traduction.")
        print(f"Détails de l'erreur : {erreur}")

        # En cas d'erreur, on retourne le texte original
        traduction_francaise = texte_ewe

    # Retour du résultat final
    return traduction_francaise


# FONCTION D'AFFICHAGE

def afficher_resultat(texte_original: str, texte_traduit: str) -> None:
    """
    Affiche le texte original et sa traduction
    """
    print("===================================")
    print("Texte original (Éwé) :")
    print(texte_original)
    print("-----------------------------------")
    print("Traduction (Français) :")
    print(texte_traduit)
    print("===================================")

# PROGRAMME PRINCIPAL

def main() -> None:
    """
    Fonction principale du programme
    """

    # Texte d'exemple en éwé
    texte_ewe = "ŋdi nyui, aleke nèle ?"

    # Appel de la fonction de traduction
    texte_francais = traduire_ewe_vers_fr(texte_ewe)

    # Affichage du résultat
    afficher_resultat(texte_ewe, texte_francais)

# POINT D'ENTREE DU PROGRAMME


if __name__ == "__main__":
    main()
