image: 2-ia
title: Des agents IA pour les équipes techniques
search: Encadrer les agents IA des équipes techniques
status: En service
theme: IA
benefit: Vos équipes utilisent l'IA avec des règles communes, et un garde-fou réduit le risque de lecture des mots de passe.
summary: Des procédures partagées et un garde-fou testé : l'agent propose, la lecture des secrets est contrôlée, une personne décide.
alt: Un ingénieur décrit la tâche à un agent IA, qui suit des procédures et des règles partagées. Un garde-fou contrôle chaque action : le code passe, une lecture de secret détectée est refusée. Des tests puis une personne relisent avant la livraison.
quote: Si je le fais deux fois, je l'automatise. Mais c'est moi qui relis.
tools: Claude Code, OpenCode, Python, GitLab CI/CD

## Le problème
Chacun utilise son assistant IA à sa façon, avec un risque : qu'il lise un mot de passe ou ignore les règles de l'entreprise.

## Ce que j'ai fait
- J'ai écrit, en tant qu'auteur principal, une bibliothèque de procédures partagées : livraison, revue de code, sécurité, coûts, performance.
- Je les ai reliées aux standards de l'entreprise.
- J'ai créé un garde-fou qui contrôle les actions de l'agent et refuse la lecture des secrets, avec ses tests automatiques.
- Le tout fonctionne avec deux assistants, depuis les mêmes fichiers.

## Le résultat
Un cadre commun à plusieurs équipes. L'agent propose, une personne décide. Un garde-fou réduit le risque, il ne le supprime pas.

## Les chiffres
- Plus de 150 cas de test sur le garde-fou, dont plus de 100 lectures de secrets simulées, toutes refusées lors des tests
- Plus de 15 procédures partagées
- 2 assistants servis par une seule source
