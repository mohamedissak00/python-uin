BOUTIQUE = "Alimentation Al Baraka"
TAUX_REMISE = 5

client = input("Nom du client : ").strip().title()
article = input("Article : ").strip().upper()
prix = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

brut = prix * quantite

remise = brut * TAUX_REMISE // 100
net = brut - remise

LARGEUR = 36
label_remise = f"Remise ({TAUX_REMISE} %)"

print("=" * LARGEUR)
print(f"{BOUTIQUE.upper():^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<20}: {article}")
print(f"{'Prix unitaire':<20}:{prix:>10} FCFA")
print(f"{'Quantité':<20}:{quantite:>10}")
print(f"{'Montant brut':<20}:{brut:>10} FCFA")
print(f"{label_remise:<20}:{remise:>10} FCFA")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<20}:{net:>10} FCFA")
print("=" * LARGEUR)
print("  Jazakoumoullahou Khayran !")