image: 6-azure
title: Un socle Azure privé par défaut
search: Azure privé par défaut avec Terraform
status: En service, travail d'équipe
theme: Sécurité
benefit: Un accès public demande une exception justifiée, et des budgets alertent en cas de dépassement.
summary: Un réseau central, des accès publics refusés par défaut et des budgets avec alertes, le tout écrit dans le code.
alt: Les administrateurs et les autres sites entrent par un VPN dans un réseau central, relié à des environnements isolés. Internet est refusé par défaut. Des règles communes couvrent les accès publics, les tailles de machines, les étiquettes et les budgets.
quote: Un accès public, ça se décide. Ça ne s'oublie pas.
tools: Azure, Azure Policy, Terraform, Terragrunt
note: Projet réalisé en équipe.

## Le problème
Dans une grande organisation, chaque équipe peut exposer un service ou créer une machine trop chère sans que personne le voie.

## Ma contribution
- J'ai participé à l'architecture réseau hub-and-spoke, aux liaisons site à site et au dimensionnement des réseaux.
- Des règles automatiques encadrent les accès publics, les tailles de machines et les étiquettes.
- Des budgets alertent en cas de dépassement.

## Le résultat
L'administration passe par un VPN, et un accès public demande une exception justifiée.

## Les chiffres
- Environ la moitié des modifications du code écrites par moi, dans une équipe
- Plus de 10 règles écrites sur mesure
- Sur un cluster Retail, environ 45 % de trafic en moins par la sortie publique, mesuré sur deux jours au plus, grâce à un accès privé au stockage et à un cache réparé. Une partie de ce trafic a changé de chemin : ce n'est pas une baisse de facture.
