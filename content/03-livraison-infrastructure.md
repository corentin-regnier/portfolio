image: 10-livraison
title: Un socle commun pour déployer en sécurité
search: Déploiement OpenTofu et Terragrunt encadré et sécurisé
status: En service, travail d'équipe
theme: Sécurité
benefit: Une fois le socle construit, vos équipes déploient elles-mêmes. Des contrôles automatiques et une relecture du plan précèdent chaque déploiement.
summary: Des modèles validés, des contrôles communs et une validation humaine : les équipes déploient elles-mêmes, dans un cadre commun.
alt: Une équipe décrit son besoin dans le code. Elle part de modèles validés, passe des contrôles de sécurité, déclare un propriétaire pour les coûts, puis une personne lit le plan et lance le déploiement. Le résultat : réseau privé, droits limités et secrets chiffrés.
quote: Mon travail est réussi quand l'équipe n'a plus besoin de moi.
tools: Terragrunt (Stacks et Units), OpenTofu, GitLab CI/CD, Conftest, Trivy, Scaleway
note: Mode de livraison conçu à plusieurs. Les modules, les Stacks, les contrôles et les pipelines sont développés en équipe.

## Le problème
Tout faire passer par les spécialistes de l'infrastructure ralentit les équipes. Mais sans cadre, les budgets dérapent et les règles de sécurité sont oubliées.

## L'idée
Rendre le chemin sécurisé plus rapide que les raccourcis. J'ai co-conçu ce mode de livraison : l'équipe déploie elle-même, à partir de modèles déjà validés et dans des limites fixées dans le code.

## Ce qui fait gagner du temps
- Les DAT (dossiers d'architecture technique) : les choix sont faits, expliqués et validés une fois pour toutes les équipes. J'en ai rédigé l'essentiel.
- Les Units : des briques normalisées, comme un réseau, un cluster ou un répartiteur de charge
- Les Stacks : des ensembles de Units prêts à poser, comme un cluster privé ou une paire de pare-feu
L'équipe assemble et règle quelques paramètres, au lieu de repartir d'une page blanche.

## La sécurité, dès le départ
- Réseau privé, et serveurs du cluster sans adresse IP publique
- Droits de chaque dépôt limités à son propre projet
- Secrets chiffrés dans Git
- Accès publics, secrets en clair et régions non autorisées recherchés par des contrôles automatiques
- Un plan relu par une personne avant chaque déploiement

## Qui répond de quoi
J'ai rédigé la règle, adoptée collectivement : l'équipe qui déploie entretient son environnement et corrige ses CVE, jusqu'à une passation acceptée. Chaque ressource déclare son propriétaire et son produit, pour savoir qui dépense quoi.

## Les chiffres
- Une dizaine de contrôles de sécurité et de conformité écrits dans le code
- Une vingtaine de dépôts d'infrastructure sur le même pipeline
- Un déploiement mesuré : réseau, passerelle et cluster Kubernetes posés dans la journée. Ce temps ne compte ni la conception de l'architecture, ni la préparation du projet, ni le long travail d'équipe sur les modèles. Ce n'est pas un délai de livraison.
