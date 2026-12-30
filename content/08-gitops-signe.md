image: 4-gitops
title: Gitless GitOps : des artefacts OCI à la place de Git
search: Gitless GitOps avec FluxCD et artefacts OCI
status: En service, signature en cible
theme: Sécurité
benefit: Vos équipes travaillent dans Git. À terme, vos clusters n'en dépendent plus et refusent toute version qui ne vient pas de votre chaîne de livraison.
summary: Plusieurs clusters pilotés depuis un seul dépôt avec FluxCD. Le gitless GitOps, où le cluster lit des artefacts OCI à la place de Git, est déjà en service sur une plateforme. Prochaine étape : la signature.
alt: Architecture cible. Un changement est contrôlé et relu dans Git. Le pipeline construit un artefact, le signe et le publie dans un registre OCI. En développement, recette et production, FluxCD vérifie la signature avant d'appliquer. Un artefact inconnu est refusé.
quote: Mon objectif : pas de signature, pas de déploiement.
tools: FluxCD, OCIRepository, Cosign, Kubernetes, Helm, Kustomize, Vault, Renovate

## Le problème
Si un cluster applique tout ce qui arrive dans un dépôt Git, un accès volé à ce dépôt suffit pour atteindre la production.

## Ce que j'ai livré (Retail)
- J'ai repris les services communs de plusieurs clusters dans FluxCD, en tant qu'auteur principal : journaux, secrets, mise à l'échelle, qualité de code.
- J'ai figé les versions des images par empreinte.
- J'ai donné à chaque équipe son espace, avec ses droits et ses limites.

## Le gitless GitOps, en clair
Git reste l'endroit où les équipes écrivent et relisent les changements. Mais le cluster ne s'y connecte plus : il lit un artefact OCI, rangé dans le même type de registre que les images.
- Le cluster n'a plus besoin d'un accès à Git : un secret de moins à protéger.
- Si Git est en panne, les clusters peuvent toujours lire leur configuration.
- La configuration se livre comme une image : une version, une empreinte, une signature.

## L'architecture cible (schéma)
J'ai mené l'étude et corédigé la décision d'architecture : remplacer les sources Git par des artefacts OCI signés.
- Le pipeline construit un artefact immuable, le signe et le publie dans le registre.
- Sur chaque cluster, FluxCD vérifie la signature avant d'appliquer une nouvelle version.
- Un artefact non signé, ou signé par un autre dépôt, est refusé.

## Où ça en est
- Gitless GitOps : déjà en service sur une autre plateforme que le Retail, sans vérification de signature pour l'instant.
- Retail : les services sont pilotés par FluxCD depuis Git. Le passage aux artefacts OCI est décidé et sera déployé progressivement.
- Prochaine étape partout : la signature obligatoire.

## Ce que le GitOps change dans la livraison
- Sans GitOps, sur d'autres produits Retail : une nouvelle version passe par une demande à l'équipe. Il faut près d'une semaine en valeur médiane, de la demande à la fin, attente et week-ends compris (24 demandes hors production).
- Avec GitOps, sur deux produits Retail, une version validée part toute seule en recette, en moins de 15 minutes (mesuré sur les premières versions, de la fusion du code au lancement du déploiement).
- Les deux durées n'ont pas le même point de départ : elles montrent surtout l'attente supprimée.
- Le passage en production reste décidé par une personne.

## Les chiffres de l'équipe
Ce sont des résultats collectifs. Ils ne mesurent pas l'effet d'un seul outil.
- Livraison d'environnements Retail pour un même produit, dans trois pays : 27 jours en valeur médiane pour les 6 derniers, contre 70 pour les 3 premiers. Délai entre la demande et la livraison, attente comprise. Ce gain date d'avant le GitOps.
- Résolution d'incident : environ 2 h 30 en valeur médiane en 2026 (75 incidents), contre 5 h en 2025 (22 incidents), en heures ouvrées. Près de 4 incidents sur 10 sont résolus en moins d'une heure ouvrée, contre 1 sur 7 en 2025.
- Mises en production sans retour arrière : 77 sur 77 en 2026, contre 69 sur 73 en 2025. Les demandes refusées ou abandonnées ne sont pas comptées.

## Les chiffres du projet
- Un seul dépôt pour piloter plusieurs clusters
- Plus de 50 images figées par empreinte
- 5 montées de version de cert-manager en une journée, sur tous les clusters
