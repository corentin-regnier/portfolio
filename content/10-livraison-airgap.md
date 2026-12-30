image: 7-airgap
title: AIRGAP : livrer sur un site déconnecté
search: Déploiement air gap Kubernetes : prototype
status: Prototype
theme: Sécurité
benefit: L'objectif : installer et mettre à jour vos applications sur un site sans Internet, avec une livraison vérifiée avant chaque installation.
summary: Prototype : installer et mettre à jour des applications sans Internet, avec une seule archive signée, adaptée à chaque client.
alt: Le client choisit son cluster, son GitOps, son registre, sa connexion et son niveau de sécurité. L'outil construit une archive signée, transportée physiquement vers le site déconnecté. Sur place, l'installation vérifie la version avant d'agir.
quote: Pas d'Internet ? Pas d'excuse.
tools: RKE2, K3s, FluxCD, Argo CD, Cilium, Cosign, GitLab CI/CD

## Le problème
Certains sites sont coupés d'Internet : c'est l'AIRGAP. Il faut y installer des applications, puis les mettre à jour, sans rien télécharger sur place. Et chaque client a déjà ses propres choix techniques.

## Ce que j'ai fait
J'ai conçu un outil de livraison modulable. Un seul fichier décrit le client, et l'outil prépare une archive signée avec son script d'installation et son mode d'emploi.

## À la carte, selon le client
- Cluster : installé par la livraison (RKE2 ou K3s), ou applications seules sur le cluster du client
- GitOps : FluxCD par défaut, le FluxCD du client, ou son Argo CD sur demande (cette dernière option n'a pas encore été testée dans un scénario complet)
- Registre d'images : fourni ou celui du client
- Connexion : site totalement coupé ou partiellement connecté
- Sécurité : durcissement CIS en option, droits complets ou limités à un espace
L'outil refuse les choix incompatibles avant même de construire la livraison.

## Des mises à jour maîtrisées
- Chaque livraison porte un numéro et sait de quelle version elle part
- Elle indique ce qui est ajouté, modifié, retiré ou inchangé
- Avec FluxCD, un saut de version ou un retour en arrière est refusé
- Relancer la même livraison est sans danger

## La sécurité
Signature, inventaire (SBOM) et preuve d'origine sont vérifiés à la construction. Sur place, rien ne s'installe si la signature ou un fichier ne correspond pas.

## Les chiffres
- 1 fichier et 10 choix pour décrire un client
- 6 scénarios de test complets réussis, de 5 à 15 minutes chacun
- 3 distributions Linux : Ubuntu, Debian, Rocky Linux
- Plus de 90 tests automatiques
