image: 1-couts
title: Jouer à Tetris avec des clusters Kubernetes
search: Facture Azure allégée et clusters Kubernetes resserrés
status: Réalisé
theme: Économies
benefit: Moins de stockage inutile, et des machines mieux remplies.
summary: Du stockage inutile supprimé : près de 10 % de moins sur la facture cloud mensuelle d'une activité Retail. Les clusters ont aussi été resserrés.
alt: Avant, six machines à moitié vides. Après, les mêmes charges tiennent sur trois machines bien remplies. Quatre étapes : mesurer, regrouper, adapter, supprimer.
quote: Un cluster à moitié vide, c'est un loyer pour des pièces où personne ne va.
tools: Kubernetes, Azure, Terraform
note: Le nombre de machines du schéma est illustratif.

## Le problème
Des plateformes Retail avec un budget d'hébergement serré, et des clusters qui réservaient plus de ressources que nécessaire.

## Ce que j'ai fait
- J'ai ajusté les ressources réservées par les applications, pour les ranger sur moins de machines.
- J'ai choisi des types de machines adaptés aux charges.
- J'ai supprimé des partages de fichiers inutiles, à l'origine du gain chiffré plus bas.

## Le résultat
Des clusters plus denses, avec des machines mieux remplies.

## Les chiffres
- Près de 10 % de moins sur la facture mensuelle, grâce au stockage supprimé.
- Le gain dû aux clusters resserrés n'est pas chiffré.
