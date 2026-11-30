# TP05 : Stock

## Question 8
Un tuple est immuable donc `vendre` fabrique un nouveau tuple avec la
quantité diminuée et le place à la même position dans la liste:
`stock[position] = (nom, prix, quantite_actuelle - quantite)`;


## Question 11
Oui`vendre` modifi la liste reçu: elle remplace le tuple de l'article
vendu Sa docstring l'indique: «modifie la liste recue»