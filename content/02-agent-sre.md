image: 8-agent-sre
title: Un agent IA SRE dans le cluster
search: Agent IA SRE : diagnostic d’incidents Kubernetes
status: Réalisé, fiabilité en test
theme: IA
benefit: L'objectif : quand un service tombe, un agent trouve la cause et répare lui-même. Pour l'instant, il identifie le problème et propose la solution, sans l'exécuter.
summary: Un agent IA cherche la cause d'un incident Kubernetes et propose le correctif, sans l'exécuter. La cible : qu'il intervienne lui-même, une fois sa fiabilité prouvée.
alt: Une alerte part d'un service du cluster vers l'agent SRE, qui lit les journaux, les métriques et l'état du cluster, puis propose un diagnostic et un correctif. Aujourd'hui, l'agent s'arrête là et une personne prend le relais. En pointillés, la cible : l'agent lance une commande ciblée, ou prépare un correctif durable dans Git, appliqué par FluxCD.
quote: À 3 h du matin, je préfère lire « résolu » que fouiller des journaux.
tools: Kubernetes, FluxCD, OCI, RBAC, LiteLLM (LLM Gateway), Prometheus, Grafana, Vault
note: Aujourd'hui, l'agent propose et n'exécute rien. Je n'ai pas encore de résultats chiffrés à montrer.

## Le problème
Pendant un incident, on perd du temps à rassembler les journaux, les métriques et l'état du cluster. Et le remède est parfois une seule commande, à condition de savoir laquelle.

## Aujourd'hui : il propose, une personne décide et applique
L'agent rassemble les indices, donne la cause probable et propose le correctif. Il n'exécute rien. Cette étape est transitoire, elle sert à tester trois choses :
- L'identification : a-t-il trouvé le vrai problème ?
- La résolution : son correctif est-il le bon ?
- Le comportement : est-il fiable et reste-t-il dans son cadre ?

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
- Pendant la transition, il peut seulement lire, sans accès aux secrets Kubernetes
- Son réseau est fermé par défaut : seuls les services utiles sont joignables
- Les données sensibles sont masquées avant l'envoi au modèle
- Les appels passent par une LLM Gateway, avec une clé et un budget plafonné. Le modèle se change dans la configuration.

## Pourquoi cette étape de transition
Une erreur en production coûte plus cher que quelques minutes de relecture. L'agent fait déjà la recherche de la cause, et l'autonomie viendra avec les preuves.

## Ce que je mesurerai
La part de correctifs proposés qui étaient justes, le temps de résolution avant et après, et le coût d'IA par incident.
