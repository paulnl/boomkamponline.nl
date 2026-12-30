---
layout: post
title: "n8n v3 is nu stabiel: wanneer en hoe stap je over?"
description: "n8n v3 is nu de stabiele versie en versie 2 krijgt alleen nog beveiligingsupdates. Lees wanneer je overstapt en hoe je dat veilig en zonder stress aanpakt."
date: 2026-12-30
category: "AI & Automatisering"
lang: nl
post_id: "n8n-v3-overstap"
image: /images/n8n-v3-overstap-header.webp
---

Misschien draaien er bij jou al een paar automatische stapjes op de achtergrond: een formulier dat binnenkomt, een bevestiging die eruit gaat, of klantgegevens die op de juiste plek terechtkomen. Als je daarvoor n8n gebruikt, is er nieuws dat goed is om even mee te nemen. De nieuwste grote versie, n8n v3, is nu de stabiele versie. Dat klinkt technisch, maar voor jou als ondernemer gaat het vooral om één vraag: wanneer maak je de overstap, en hoe doe je dat zonder gedoe?

## Wat is er veranderd bij n8n?

Volgens het n8n-blog is versie 3.4.1 de eerste stabiele release van n8n v3. Sinds 1 december is v3 de standaardversie op n8n Cloud, Docker Hub en GitHub. Dat betekent niet dat alles opeens anders is, maar wel dat de koers duidelijk is.

Versie 2 krijgt vanaf nu alleen nog beveiligingsupdates en oplossingen voor kritieke fouten, tot minstens 1 december 2027. Nieuwe functies verschijnen alleen nog in versie 3. Gebruik je nog versie 1, dan is het slim om te weten dat de ondersteuning daarvoor stopt op 31 januari 2027. Je kunt trouwens niet direct van versie 1 naar versie 3; dan stap je eerst over naar versie 2.

## Wat betekent dit praktisch voor jou?

Als je n8n via de cloud gebruikt, gebeurt er niets vanzelf. Je kiest zelf wanneer je overstapt door je n8n-versie aan te passen. Dat geeft rust: je kunt het plannen op een moment dat het jou uitkomt.

Draai je n8n zelf op een server, dan is er één belangrijk punt. De labels “latest” en “stable” verwijzen nu naar versie 3. Werk je met automatische updates, zet dan voorlopig versie 2 vast totdat je zeker weet dat jouw workflows klaar zijn voor de overstap.

Wat je ervan merkt op de langere termijn? Nieuwe mogelijkheden komen alleen nog binnen op versie 3. Denk aan handige verbeteringen in de editor en aan de manier waarop n8n omgaat met berekeningen in workflows. Zo gebruikt de editor nu standaard QuickJS om expressies te beoordelen, in een afgeschermde omgeving. Dat is vooral een technische verandering, maar het maakt het gebruik wel veiliger.

Het belangrijkste praktische punt: versie 2 blijft nog even veilig te gebruiken door de beveiligingsupdates, maar uitstellen tot het laatste moment maakt de overstap later vaak onnodig stressvol.

## Zo pak je de overstap rustig aan

Je hoeft vandaag nog niets overhaast te doen. Een goede eerste stap is klein en geeft meteen inzicht.

- **Open het migratierapport.** Dit vind je in n8n onder Instellingen > Migratierapport, op versie 2.39 of nieuwer. Werk daarom eerst bij naar de nieuwste versie 2, want daar staat de meest actuele versie van het rapport. Beheerders zien alle workflows, andere gebruikers zien de workflows die zij mogen bewerken.
- **Los de aandachtspunten op.** Het rapport laat zien wat aandacht nodig heeft. Je kunt dingen aanpassen of bewust als “niet oplossen” markeren. Je kunt ook meerdere workflows tegelijk behandelen en filteren op bijvoorbeeld project, eigenaar of wanneer een workflow voor het laatst draaide. Bij elk punt staat uitleg en een inschatting van de impact.
- **Maak een volledige back-up.** Doe dit voordat je echt overstapt.
- **Test eerst, dan pas live.** Upgrade eerst een test- of stagingomgeving en daarna pas je productieomgeving.
- **Weet dat teruggaan niet zomaar kan.** De overstap naar versie 3 is eenrichtingsverkeer. Terug naar versie 2 kan alleen door je back-up terug te zetten.

Een paar zaken om extra op te letten, omdat het rapport ze niet allemaal voor je oplost:

- Oude “legacy” onderdelen zijn verwijderd, zoals Function, Function Item, Item Lists, Cron, Interval en oudere AI Agent-versies. Meestal is er een directe vervanger.
- Bij Slack-gegevens is nu een ondertekeningsgeheim nodig.
- Draai je n8n zelf, dan werkt installatie via npm of npx niet meer. n8n draait via Docker; de “one-line setup” uit de documentatie is de snelste manier om over te stappen.
- Er is standaard een strenger beveiligingsbeleid actief voor inhoud (Content Security Policy). Dat is vooral relevant als jouw reverse proxy eigen scripts toevoegt of een eigen koptekst daarvoor instelt.
- AI Transform-onderdelen worden niet automatisch omgezet. Zet die vóór de upgrade om naar Code-onderdelen via het migratierapport.
- Sommige gepubliceerde workflows starten na de upgrade niet meer vanzelf, bijvoorbeeld als ze nog een verwijderd onderdeel gebruiken of als een Slack Trigger geen ondertekeningsgeheim heeft. Controleer die dus extra.
- Oudere AI Agent-versies (lager dan versie 2) en oude agentmodi worden niet automatisch gemigreerd. Kijk na de aanpassing goed of de workflow nog doet wat je verwacht.

Tip: in het migratierapport kun je ook hulp van AI inschakelen. De n8n MCP-server kan het rapport lezen en workflows helpen migreren vanuit een MCP-client zoals Claude of ChatGPT. Je moet dan wel per workflow MCP-toegang aanzetten.

## Veiligheid: even bijwerken loont

Op 23 december 2026 publiceerde n8n een beveiligingsupdate met zeven meldingen, waaronder meerdere met hoge ernst. Daarbij ging het onder andere om situaties waarin iemand met bepaalde rechten code op de host kon uitvoeren, of waarbij gegevens uit het geheugen bloot konden komen. Ook waren er problemen rond het installeren of laden van community-pakketten terwijl dat juist uit stond, een SQL-injectie in de MySQL-node onder een specifieke instelling, en een kwestie waarbij projectbeperkingen voor externe geheimen niet goed werden afgedwongen bij het testen of koppelen van gegevens.

Voor deze punten zijn oplossingen uitgebracht in gepatchte versies, waaronder een bijgewerkte versie 2 en een bijgewerkte stabiele versie 3. Gebruik je n8n in de cloud, dan is je omgeving automatisch bijgewerkt. Beheer je n8n zelf en draai je een versie onder de genoemde fixes, dan is het verstandig om zo snel als het netjes kan bij te werken. Draai je al op de nieuwste patch van jouw versie, dan hoeft er niets.

## Mijn advies

Zie deze update niet als een groot IT-project, maar als gewoon onderhoud aan iets waar je bedrijf op leunt. Begin met het migratierapport, zodat je weet waar je staat. Plan de overstap op een rustig moment, maak een back-up en test eerst. En neem de beveiligingsupdate serieus, zeker als je zelf host. Zo houd je je automatiseringen betrouwbaar, zonder verrassingen op een drukke werkdag.

Wil je samen kijken wat n8n v3 voor jouw workflows betekent en hoe je veilig overstapt? [Neem gerust contact op](https://boomkamponline.nl/#contact), dan denk ik met je mee.

## Bronnen

- [n8n Blog: n8n v3 is here - what you need to know (2 december 2026)](https://blog.n8n.io/n8n-v3-is-here)
- [n8n Docs: Release notes](https://docs.n8n.io/release-notes.md)
- [n8n Community: Security update — 23 December 2026](https://community.n8n.io/t/security-update-23-december-2026/339735)
