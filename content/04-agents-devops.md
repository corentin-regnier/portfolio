image: 9-hermes
title: Une équipe d'agents IA pour le DevOps
status: À l'essai, avec approbation humaine
theme: IA
benefit: L'objectif : des vérifications préparées par des agents, qu'une personne relit et approuve.
summary: Des agents IA spécialisés préparent les vérifications et les mises à jour. Une personne approuve avant chaque action.
alt: Une demande, une tâche planifiée ou un événement arrive à Hermes, qui choisit un agent spécialisé : dépôts, pipelines ou diagnostic. Des fichiers AGENTS.md fixent les règles et une LLM Gateway donne accès aux modèles. Le résultat est une proposition. Une personne l'approuve avant l'exécution.
quote: Un agent, ça se cadre comme un nouveau collègue : des règles et des accès limités.
tools: Hermes, AGENTS.md, LiteLLM (LLM Gateway), GitLab CI/CD, Helm
note: Les agents n'agissent jamais sans l'accord d'une personne. À l'essai depuis décembre 2026 : je n'ai pas encore de résultats chiffrés à montrer.

## Le problème
Suivre beaucoup de dépôts et d'équipes prend du temps : vérifier les règles, lire les pipelines en échec, préparer les mises à jour. Et un agent sans cadre peut faire n'importe quoi.

## Ils préparent, une personne approuve
- Hermes confie chaque tâche à un agent spécialisé.
- Des fichiers AGENTS.md fixent leurs règles, leurs limites et leur façon de travailler.
- Chaque agent rend une proposition. Une personne relit, puis approuve ou refuse. Sans son accord, rien n'est appliqué.

## Les tâches visées en premier
- Conformité des dépôts : comparer chaque dépôt aux règles communes, puis proposer la correction
- Mises à jour : lire les notes de version, signaler ce qui peut casser et préparer la demande de fusion
- Pipelines : lire le journal d'un job en échec ou trop lent, donner la cause probable et proposer un correctif
- Diagnostic difficile : recouper journaux, configuration et derniers changements
Elles ont trois points communs : elles reviennent souvent, elles se relisent vite et une erreur ne casse rien, puisque la demande de fusion attend une personne.

## Pourquoi pas tout automatique
Un agent peut se tromper avec assurance. Il prend en charge la préparation, qui est longue, et la décision reste humaine.

## Le cadre, tel que je le conçois
- Un conteneur isolé, avec une version figée, et un espace de travail neuf pour chaque tâche
- Des règles rangées dans Git : chaque changement est relu
- Un compte par agent, limité aux dépôts et aux outils de sa tâche
- Pour proposer, l'agent ouvre une demande de fusion, sans pouvoir la valider
- Aucun secret de production, et des accès réseau limités à une liste
- Une clé et un budget plafonné par agent. Les modèles se changent dans la configuration.

## Ce que je mesurerai
La part de propositions acceptées sans correction, les heures gagnées par semaine et le coût d'IA par mois.
