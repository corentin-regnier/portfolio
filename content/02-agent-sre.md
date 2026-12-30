image: 8-agent-sre
title: Un agent IA SRE dans le cluster
status: Réalisé, avec approbation humaine
theme: IA
benefit: L'objectif : quand un service tombe, un agent trouve la cause et répare lui-même. Pour l'instant, une personne vérifie chaque correctif, le temps de prouver que l'agent est fiable.
summary: Un agent IA cherche la cause d'un incident Kubernetes et prépare le correctif. Une personne le vérifie, étape de transition avant de laisser l'agent intervenir seul.
alt: Une alerte part d'un service du cluster vers l'agent SRE, qui lit les journaux, les métriques et l'état du cluster, puis propose un diagnostic et un correctif. Pendant l'étape de transition, une personne approuve. Ensuite vient l'action : une commande ciblée, ou un correctif durable dans Git, appliqué par FluxCD.
quote: À 3 h du matin, je préfère lire « résolu » que fouiller des journaux.
tools: Kubernetes, FluxCD, OCI, RBAC, LiteLLM (LLM Gateway), Prometheus, Grafana, Vault
note: Aujourd'hui, une personne approuve chaque action de l'agent. Je n'ai pas encore de résultats chiffrés à montrer.

## Le problème
Pendant un incident, on perd du temps à rassembler les journaux, les métriques et l'état du cluster. Et le remède est parfois une seule commande, à condition de savoir laquelle.

## Aujourd'hui : il prépare, une personne vérifie
L'agent rassemble les indices, donne la cause probable et prépare le correctif. Une personne relit, puis approuve ou refuse. Cette étape est transitoire : elle sert à mesurer la fiabilité de l'agent sur de vrais incidents.

## La cible : il intervient lui-même
Quand ses correctifs auront prouvé leur fiabilité, l'agent pourra les appliquer sans attendre, dans les limites fixées par son cadre.

## Deux façons de réparer
- Une commande ciblée, quand il faut débloquer un service tout de suite
- Un correctif durable, quand la configuration est en cause : modifié dans Git, puis appliqué par FluxCD. À terme, il sera publié en artefact OCI signé et vérifié.
Un même incident peut demander les deux.

## Les incidents visés
Ce sont des exemples types, pas une liste d'incidents déjà traités.
- Bases de données : un nœud revient avec des données en retard, ou une transaction oubliée bloque toutes les autres
- Recherche : des fragments d'index restent non attribués après une panne
- Files de messages : un disque presque plein bloque les envois
- Caches : une réplique décroche et recommence sans fin une copie complète
- Réseau et accès : un certificat ne se renouvelle plus, ou la résolution de noms sature
- Secrets : le coffre reste verrouillé après un redémarrage. L'agent prévient, seule une personne le déverrouille.
- Kubernetes et GitOps : un conteneur manque de mémoire, ou un déploiement est figé

## Le cadre, tel que je le conçois
- L'agent est un service du cluster comme un autre, isolé dans son propre espace
- Pendant la transition, il peut seulement lire tant que personne n'a approuvé, sans accès aux secrets Kubernetes
- Son réseau est fermé par défaut : seuls les services utiles sont joignables
- Les données sensibles sont masquées avant l'envoi au modèle
- Les appels passent par une LLM Gateway, avec une clé et un budget plafonné. Le modèle se change dans la configuration.

## Pourquoi cette étape de transition
Une erreur en production coûte plus cher que quelques minutes de relecture. L'agent fait déjà la recherche de la cause, et l'autonomie viendra avec les preuves.

## Ce que je mesurerai
La part de correctifs proposés qui étaient justes, le temps de résolution avant et après, et le coût d'IA par incident.
