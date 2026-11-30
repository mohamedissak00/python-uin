# TP03 : Caisse

## Question 7
J'ai utilisé `while`, car on ne sait pas à l'avance combien d'articles seront
saisis: la boucle s'arrête quand l'utilisateur valide un nom vide

## Question 8
Si on valide un nom vide dès le premier article `nombre` vaut 0 et le total
aussi : lerécapitulatif afficherait des zéros  ce qui n'a pas de sens J'ai
corrigé avec `if nombre == 0 qui affiche « Aucun article saisi » à la place