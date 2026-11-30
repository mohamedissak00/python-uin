"""Caisse du magasin, réorganisée en fonctions."""

SEUIL_10 = 50000
SEUIL_5 = 20000
TAUX_10 = 0.10
TAUX_5 = 0.05
FRAIS_MOBILE_POURCENT = 1
LARGEUR = 50


def calculer_taux_remise(montant: int) -> float:
    """Renvoie 0.10, 0.05 ou 0 selon le montant total."""
    if montant >= SEUIL_10:
        return TAUX_10
    if montant >= SEUIL_5:
        return TAUX_5
    return 0.0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs (un entier)."""
    # On pass par un prctage entier pour éviter les errrdes floa
    pourcent = round(calculer_taux_remise(montant) * 100)
    return montant * pourcent // 100


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais : 1 % en paiement mobile (M), sinon 0."""
    if mode == "M":
        return net * FRAIS_MOBILE_POURCENT // 100
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, puis FCFA."""
    return f"{montant:,}".replace(",", " ") + " FCFA"


def saisir_entier_positif(message: str) -> int:
    """Redemande tant que l'entier saisi n'est pas strictement positif."""
    while True:
        texte = input(message).strip()
        if texte.isdigit() and int(texte) > 0:
            return int(texte)
        print("Entrez un entier strictement positif.")


def saisir_mode_paiement() -> str:
    """Renvoie E, M ou C, en redemandant tant que la réponse est invalide."""
    while True:
        mode = input("Paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Réponse invalide, recommencez.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    montant = prix_unitaire * quantite
    print(f"{article:<16}{quantite:>4} x {prix_unitaire:>8}{montant:>10} FCFA")


def afficher_recapitulatif(
    nombre: int, total: int, remise: int, frais: int, net: int
) -> None:
    """Affiche le bas du ticket."""
    print("=" * LARGEUR)
    print(f"{'Nombre d articles':<24}{nombre:>16}")
    print(f"{'Montant brut':<24}{formater_montant(total):>16}")
    print(f"{'Remise':<24}{formater_montant(remise):>16}")
    print(f"{'Frais':<24}{formater_montant(frais):>16}")
    print(f"{'NET À PAYER':<24}{formater_montant(net):>16}")
    print("=" * LARGEUR)


def main() -> None:
    """Enchaîne la saisie, les calculs et l'affichage."""
    total = 0
    nombre = 0

    print("=" * LARGEUR)
    print("CAISSE".center(LARGEUR))
    print("=" * LARGEUR)

    while True:
        article = input("Article (vide pour terminer) : ").strip().upper()
        if article == "":
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(article, quantite, prix)
        total += prix * quantite
        nombre += 1

    if nombre == 0:
        print("Aucun article saisi.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    if mode == "C":
        print("Montant inscrit au cahier du client.")
    net += frais

    afficher_recapitulatif(nombre, total, remise, frais, net)


if __name__ == "__main__":
    main()