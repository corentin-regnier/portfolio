image: 3-scaleway
title: Un cloud français en plus d'Azure
status: En service, en préproduction
theme: Cloud
benefit: Vous pouvez choisir un hébergeur français, avec des données en Europe, et comparer son prix à celui d'Azure.
summary: Scaleway en plus d'Azure, avec un modèle réutilisable. Coût estimé 28 % plus bas pour un environnement de petite taille, au tarif public sans réservation.
alt: Le client choisit entre un cloud français et un hyperscaler. Un modèle commun, avec OpenTofu, Terragrunt, Ansible, GitLab CI/CD et FluxCD, prépare le déploiement. Une personne le valide, puis il part chez Scaleway. Azure reste proposé.
quote: Le bon cloud, c'est celui qui répond au besoin du client.
tools: Scaleway, OpenTofu, Terragrunt, Ansible, Kubernetes, FluxCD, GitLab CI/CD
note: Les modules et les pipelines communs sont développés en équipe.

## Le contexte
Certains clients veulent un cloud souverain, d'autres un hyperscaler. Il fallait donc proposer Scaleway, un cloud français, en plus d'Azure, avec un modèle solide pour y installer des applications qui tournaient sur Azure.

## Pourquoi Scaleway
- Un fournisseur français et des données hébergées en Europe, pour les clients qui le demandent
- Un coût estimé plus bas pour un environnement de petite taille

## Pourquoi garder Azure
Scaleway propose moins de services managés et moins de régions. Azure reste donc proposé aux clients qui veulent un hyperscaler. Le coût et le niveau de service se comparent au cas par cas : l'écart de prix change avec la taille, et peut s'inverser sur un environnement plus grand.

## Ce que j'ai fait
J'ai été l'un des principaux contributeurs de cette nouvelle option, sur l'infrastructure et la configuration.
- OpenTofu et Terragrunt : réseaux privés, clusters Kubernetes, répartiteurs de charge, droits d'accès
- Ansible : la machine qui déploie les applications et ses outils
- Réseau : raccordement au réseau privé existant et sorties vers Internet filtrées, avec l'équipe plateforme
- Pipelines : des garde-fous reversés dans l'outillage commun, au profit des autres projets

## Comment ça marche
L'équipe décrit son besoin dans le code. Les contrôles s'exécutent et le plan montre ce qui va changer. Une personne le lit, puis lance le déploiement.

## Le résultat
Deux environnements de préproduction en service. Le second a réutilisé le modèle du premier. Le premier a été remis à l'équipe qui l'exploite, avec sa documentation.

## Les chiffres
- Second environnement monté en 5 jours ouvrés, contre 7 pour le premier, du réseau à l'application. La préparation n'est pas comprise : 9 à 10 jours calendaires à chaque fois.
- Coût estimé 28 % plus bas que sur Azure (petite taille, même capacité, tarifs publics de décembre 2026, sans réservation). Avec une réservation de 3 ans, Azure est moins cher.
- Une dizaine de briques OpenTofu, sur deux environnements
- Une dizaine de rôles Ansible pour la machine de déploiement
