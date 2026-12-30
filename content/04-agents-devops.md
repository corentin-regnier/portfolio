image: 9-hermes
title: Une équipe d'agents IA pour le DevOps
search: Agents IA pour le DevOps
status: Réalisé, fiabilité en test
theme: IA
benefit: L'objectif : des agents qui prennent en charge les vérifications répétitives. Pour l'instant, ils proposent et une personne décide.
summary: Des agents IA spécialisés préparent les vérifications et les mises à jour. Ils proposent sans exécuter. La cible : agir seuls sur les tâches où leur fiabilité est prouvée.
alt: Une demande, une tâche planifiée ou un événement arrive à Hermes, qui choisit un agent spécialisé : dépôts, pipelines ou diagnostic. Des fichiers AGENTS.md fixent les règles et une LLM Gateway donne accès aux modèles. Le résultat est une proposition : une personne relit, décide et applique. En pointillés, la cible : une action directe sur les tâches jugées fiables.
quote: Un agent, ça se cadre comme un nouveau collègue : des règles et des accès limités.
tools: Hermes, AGENTS.md, LiteLLM (LLM Gateway), GitLab CI/CD, Helm
note: Aujourd'hui, les agents proposent et n'exécutent rien. Je n'ai pas encore de résultats chiffrés à montrer.

## Le problème
Suivre beaucoup de dépôts et d'équipes prend du temps : vérifier les règles, lire les pipelines en échec, préparer les mises à jour. Et un agent sans cadre peut faire n'importe quoi.

## Aujourd'hui : ils proposent, une personne décide et applique
- Hermes confie chaque tâche à un agent spécialisé.
- Des fichiers AGENTS.md fixent leurs règles, leurs limites et leur façon de travailler.
- Chaque agent rend une proposition. Une personne relit, décide et applique. Cette étape sert à tester leur fiabilité.

## La cible : agir seuls sur les tâches fiables
Un agent gagnera le droit d'agir tâche par tâche, une fois ses propositions jugées fiables. Les actions à risque resteront soumises à une personne.

## Les tâches visées en premier
- Conformité des dépôts : comparer chaque dépôt aux règles communes, puis proposer la correction
- Mises à jour : lire les notes de version, signaler ce qui peut casser et préparer la demande de fusion
- Pipelines : lire le journal d'un job en échec ou trop lent, donner la cause probable et proposer un correctif
- Diagnostic difficile : recouper journaux, configuration et derniers changements
Elles ont trois points communs : elles reviennent souvent, elles se relisent vite et une erreur ne casse rien, puisque la demande de fusion attend une personne.

## Pourquoi cette étape de transition
Un agent peut se tromper avec assurance. Il prend déjà en charge la préparation, qui est longue, et l'autonomie viendra avec les preuves.

## Le cadre, tel que je le conçois
- Un conteneur isolé, avec une version figée, et un espace de travail neuf pour chaque tâche
- Des règles rangées dans Git : chaque changement est relu
- Un compte par agent, limité aux dépôts et aux outils de sa tâche
- Pour proposer, l'agent ouvre une demande de fusion, sans pouvoir la valider
- Aucun secret de production, et des accès réseau limités à une liste
- Une clé et un budget plafonné par agent. Les modèles se changent dans la configuration.

## Ce que je mesurerai
La part de propositions acceptées sans correction, les heures gagnées par semaine et le coût d'IA par mois.
