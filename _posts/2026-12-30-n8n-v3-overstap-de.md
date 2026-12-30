---
layout: post
title: "n8n v3 ist jetzt stabil: Wann und wie steigst du um?"
description: "n8n v3 ist jetzt die stabile Version und Version 2 erhält nur noch Sicherheitsupdates. Erfahre, wann und wie du sicher und ohne Stress umsteigst."
date: 2026-12-30
category: "KI & Automatisierung"
lang: de
post_id: "n8n-v3-overstap"
permalink: /blog/de/2026/12/n8n-v3-overstap-de/
redirect_from:
  - /blog/2026/12/n8n-v3-overstap-de/
image: /images/n8n-v3-overstap-header-de.webp
---

Vielleicht laufen bei dir im Hintergrund schon ein paar automatische Schritte: ein Formular, das eingeht, eine Bestätigung, die rausgeht, oder Kundendaten, die am richtigen Ort landen. Wenn du dafür n8n nutzt, gibt es Neuigkeiten, die du gut im Blick behalten solltest. Die neueste große Version, n8n v3, ist jetzt die stabile Version. Das klingt technisch, aber für dich als Unternehmer geht es vor allem um eine Frage: Wann steigst du um, und wie machst du das ohne Stress?

## Was hat sich bei n8n geändert?

Laut dem n8n-Blog ist Version 3.4.1 das erste stabile Release von n8n v3. Seit dem 1. Dezember ist v3 die Standardversion auf n8n Cloud, Docker Hub und GitHub. Das bedeutet nicht, dass sich alles auf einmal ändert, aber der Kurs ist damit klar.

Version 2 bekommt ab jetzt nur noch Sicherheitsupdates und Lösungen für kritische Fehler, bis mindestens zum 1. Dezember 2027. Neue Funktionen erscheinen nur noch in Version 3. Nutzt du noch Version 1, ist es gut zu wissen, dass der Support dafür am 31. Januar 2027 endet. Du kannst außerdem nicht direkt von Version 1 auf Version 3 wechseln; du steigst dann erst auf Version 2 um.

## Was bedeutet das praktisch für dich?

Wenn du n8n über die Cloud nutzt, passiert nichts von selbst. Du entscheidest selbst, wann du umsteigst, indem du deine n8n-Version anpasst. Das gibt Ruhe: Du kannst es auf einen Zeitpunkt legen, der dir passt.

Betreibst du n8n selbst auf einem Server, gibt es einen wichtigen Punkt. Die Labels „latest“ und „stable“ verweisen jetzt auf Version 3. Wenn du mit automatischen Updates arbeitest, halte Version 2 vorläufig fest, bis du sicher bist, dass deine Workflows bereit für den Umstieg sind.

Was merkst du davon auf längere Sicht? Neue Möglichkeiten kommen nur noch in Version 3. Denk an praktische Verbesserungen im Editor und an die Art, wie n8n mit Berechnungen in Workflows umgeht. So nutzt der Editor jetzt standardmäßig QuickJS, um Ausdrücke in einer abgeschirmten Umgebung auszuwerten. Das ist vor allem eine technische Änderung, macht die Nutzung aber sicherer.

Der wichtigste praktische Punkt: Dank der Sicherheitsupdates bleibt Version 2 noch eine Weile sicher zu nutzen. Aber das Aufschieben bis zum letzten Moment macht den Umstieg später oft unnötig stressig.

## So gehst du den Umstieg in Ruhe an

Du musst heute noch nichts überstürzen. Ein guter erster Schritt ist klein und verschafft dir sofort einen Überblick.

- **Öffne den Migrationsbericht.** Du findest ihn in n8n unter Einstellungen > Migrationsbericht, ab Version 2.39. Aktualisiere also zuerst auf die neueste Version 2, denn dort steht die aktuellste Version des Berichts. Administratoren sehen alle Workflows, andere Nutzer sehen die Workflows, die sie bearbeiten dürfen.
- **Löse die Handlungspunkte.** Der Bericht zeigt, was Aufmerksamkeit braucht. Du kannst Dinge anpassen oder bewusst als „nicht lösen“ markieren. Du kannst auch mehrere Workflows gleichzeitig bearbeiten und zum Beispiel nach Projekt, Eigentümer oder dem letzten Lauf filtern. Bei jedem Punkt stehen eine Erklärung und eine Einschätzung der Auswirkungen.
- **Mach ein vollständiges Backup.** Tu das, bevor du wirklich umsteigst.
- **Teste zuerst, dann erst live.** Aktualisiere zuerst eine Test- oder Staging-Umgebung und danach erst deine Produktionsumgebung.
- **Bedenke, dass ein Zurückwechseln nicht einfach so geht.** Der Umstieg auf Version 3 ist eine Einbahnstraße. Zurück zu Version 2 kommst du nur, indem du dein Backup wiederherstellst.

Ein paar Punkte, auf die du extra achten solltest, weil der Bericht sie nicht alle für dich löst:

- Alte „Legacy“-Bausteine wurden entfernt, wie Function, Function Item, Item Lists, Cron, Interval und ältere AI-Agent-Versionen. Meist gibt es einen direkten Ersatz.
- Bei Slack-Daten wird jetzt ein Unterschriftengeheimnis (Signing Secret) benötigt.
- Betreibst du n8n selbst, funktioniert die Installation über npm oder npx nicht mehr. n8n läuft über Docker; das „One-Line-Setup“ aus der Dokumentation ist der schnellste Weg zum Umstieg.
- Standardmäßig ist eine strengere Content Security Policy aktiv. Das ist vor allem relevant, wenn dein Reverse Proxy eigene Skripte hinzufügt oder dafür einen eigenen Header setzt.
- AI-Transform-Bausteine werden nicht automatisch umgewandelt. Wandle sie vor dem Upgrade über den Migrationsbericht in Code-Bausteine um.
- Manche veröffentlichten Workflows starten nach dem Upgrade nicht mehr automatisch, zum Beispiel wenn sie noch einen entfernten Baustein nutzen oder ein Slack Trigger kein Unterschriftengeheimnis hat. Prüfe diese also besonders gründlich.
- Ältere AI-Agent-Versionen (niedriger als Version 2) und alte Agent-Modi werden nicht automatisch migriert. Prüfe nach der Anpassung gut, ob der Workflow noch tut, was du erwartest.

Tipp: Im Migrationsbericht kannst du auch Hilfe von KI einschalten. Der n8n-MCP-Server kann den Bericht lesen und beim Migrieren von Workflows aus einem MCP-Client wie Claude oder ChatGPT helfen. Dafür musst du allerdings pro Workflow den MCP-Zugriff aktivieren.

## Sicherheit: Aktualisieren lohnt sich

Am 23. Dezember 2026 veröffentlichte n8n ein Sicherheitsupdate mit sieben Meldungen, darunter mehrere mit hohem Schweregrad. Dabei ging es unter anderem um Situationen, in denen jemand mit bestimmten Rechten Code auf dem Host ausführen konnte oder Daten aus dem Speicher offengelegt werden konnten. Außerdem gab es Probleme beim Installieren oder Laden von Community-Paketen, obwohl das gerade deaktiviert war, eine SQL-Injection in der MySQL-Node unter einer bestimmten Einstellung und ein Fall, in dem Projektbeschränkungen für externe Geheimnisse beim Testen oder Verbinden von Zugangsdaten nicht richtig durchgesetzt wurden.

Für diese Punkte sind Lösungen in gepatchten Versionen erschienen, darunter einer aktualisierten Version 2 und einer aktualisierten stabilen Version 3. Nutzt du n8n in der Cloud, wird deine Umgebung automatisch aktualisiert. Verwaltest du n8n selbst und betreibst eine Version unterhalb der genannten Fixes, ist es ratsam, so bald wie sauber möglich zu aktualisieren. Läufst du schon auf dem neuesten Patch deiner Version, musst du nichts tun.

## Mein Rat

Sieh dieses Update nicht als großes IT-Projekt, sondern als ganz normale Wartung an etwas, auf das sich dein Unternehmen verlässt. Fang mit dem Migrationsbericht an, damit du weißt, wo du stehst. Plane den Umstieg für einen ruhigen Moment, mach ein Backup und teste zuerst. Und nimm das Sicherheitsupdate ernst, besonders wenn du selbst hostest. So bleiben deine Automatisierungen zuverlässig, ohne Überraschungen an einem vollen Arbeitstag.

Möchtest du gemeinsam anschauen, was n8n v3 für deine Workflows bedeutet und wie du sicher umsteigst? [Melde dich gerne](https://boomkamponline.nl/#contact), dann denke ich mit dir mit.

## Quellen

- [n8n Blog: n8n v3 is here - what you need to know (2. Dezember 2026)](https://blog.n8n.io/n8n-v3-is-here)
- [n8n Docs: Release notes](https://docs.n8n.io/release-notes.md)
- [n8n Community: Security update — 23 December 2026](https://community.n8n.io/t/security-update-23-december-2026/339735)
