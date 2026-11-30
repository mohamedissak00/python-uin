
SEUIL_10 = 50000
TAUX_10 = 10
SEUIL_5 = 20000
TAUX_5 = 5
FRAIS_MOBILE = 1
LARGEUR = 50

total = 0
nombre = 0

print("=" * LARGEUR)
print("CAISSE".center(LARGEUR))
print("=" * LARGEUR)



while True:
    nom = input("Article (vide pour terminer) : ").strip().upper()
    if nom == "":
        break
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))

    if prix <= 0 or quantite <= 0:
        print("Prix et quantité doivent être positifs : article ignoré.")
        continue

    montant = prix * quantite
    total += montant
    nombre += 1
    print(f"{nom:<16}{quantite:>4} x {prix:>8}{montant:>10} FCFA")


if nombre == 0:
    print("Aucun article saisi.")
else:
    # Partie B : remise selon le total
    if total >= SEUIL_10:
        taux = TAUX_10
    elif total >= SEUIL_5:
        taux = TAUX_5
    else:
        taux = 0
    remise = total * taux // 100
    net = total - remise

    # Partie C : mode de paiement
    while True:
        mode = input("Paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            break
        print("Réponse invalide, recommencez.")

    frais = 0
    match mode:
        case "E":
            pass
        case "M":
            frais = net * FRAIS_MOBILE // 100
            net += frais
        case "C":
            print("Montant inscrit au cahier du client.")

    print("=" * LARGEUR)
    print(f"{'Nombre d articles':<24}{nombre:>10}")
    print(f"{'Montant brut':<24}{total:>10} FCFA")
    print(f"{'Remise':<24}{remise:>10} FCFA")
    print(f"{'Frais':<24}{frais:>10} FCFA")
    print(f"{'NET À PAYER':<24}{net:>10} FCFA")
    print("=" * LARGEUR)