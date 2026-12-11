---
layout: post
title: "Bald kommt kein Besucher, sondern ein KI-Agent"
description: "KI-Agenten werden die neuen Besucher deiner Website. Was das Personal Agent Protocol ändert, warum Websites Agenten blockieren und was du jetzt regeln kannst."
date: 2026-11-24
category: "Webentwicklung"
lang: de
post_id: "agents-als-bezoeker"
permalink: /blog/de/2026/11/agents-als-bezoeker-de/
redirect_from:
  - /blog/2026/11/agents-als-bezoeker-de/
image: /images/agents-als-bezoeker-og-de.jpg
---

Agents als Besucher: Ist deine Website dafür bereit?

Die meisten Websites sind für jemanden gebaut, der mit einer Maus klickt. Diese Annahme stimmt immer seltener. Ein kleiner, aber wachsender Teil deiner Besuche kommt von einem Assistenten, der im Auftrag jemand anderes schaut, vergleicht und manchmal auch handelt.

Das ist nicht dasselbe wie eine Suchmaschine, die deine Seite indexiert. Ein Suchbot liest und geht wieder. Ein Agent liest, stellt eine Anschlussfrage, füllt ein Formular aus oder versucht etwas zu bestellen. Darauf sind die meisten Sites nicht eingerichtet.

Was gerade passiert

Am 6. Oktober 2026 kündigte Sierra das Personal Agent Protocol an. Es ist ein offener Standard dafür, wie persönliche KI-Agenten mit Unternehmen sprechen. Sierra entwickelt es unter anderem mit Meta, Genesys, Shopify, Stripe und Walmart, und es baut auf OAuth auf.

Achtung: Es ist noch ein Konzept, und es ist nicht das einzige Protokoll. Stripe und Shopify sind auch an einem konkurrierenden Protokoll von Visa beteiligt.

Die Idee dahinter ist einfach. Derzeit nutzen Agenten Websites meist so, wie es Menschen tun: Sie laden Seiten und klicken durch Formulare. Für ein Unternehmen gibt es dann zwei Möglichkeiten: alles blockieren oder den Agenten das tun lassen, was der Kunde auch darf. Keines von beidem ist gut.

Das Protokoll dreht das um:

Der Agent macht deutlich, wer er ist, und beginnt als Gast.
Er erhält erst dann Zugriff auf das Konto des Kunden, wenn dieser sich selbst anmeldet und zustimmt.
Der Kunde entscheidet selbst, ob der Agent nur lesen oder auch ändern darf.
Das Unternehmen entscheidet, ob der Agent über die Website, über die API oder über einen eigenen Agenten arbeitet.

Das klingt technisch, aber der Kern ist organisatorisch: Du bekommst eine einladende Vordertür für Software, statt eines Schlosses an der Tür.

Warum Sites jetzt schon Agenten blockieren

Gleichzeitig siehst du die Gegenbewegung. Immer mehr Websites weisen KI-Agenten ab, manchmal aus Prinzip, oft aus Not. Die Gründe sind nachvollziehbar:

Kosten. Ein Agent, der Hunderte Seiten durchsucht, kostet Bandbreite und Rechenzeit.
Datenlecks. Ein Agent mit den Anmeldedaten eines Kunden kann mehr tun als beabsichtigt.
Falsche Erkennung. Echte Suchmaschinen werden versehentlich ausgesperrt und verschwinden aus den Ergebnissen.
Unvorhersehbares Verhalten. Formulare, die ein Agent ausfüllt, liefern Chaos.

Blockieren ist also nicht dumm. Aber es ist auch keine Strategie. Wer alles dichtmacht, kann aus den Antworten verschwinden, in denen seine Kunden suchen.

Drei Arten von Agentenverkehr

Es hilft, zu unterscheiden. Nicht jeder Agent verlangt dasselbe von deiner Site.

Such- und Antwort-Bots. Sie lesen deine Seiten, um eine Antwort geben zu können. Sie wollen sauberes HTML, eine klare Struktur und keinen Login.
Assistenten deiner Besucher. Sie vergleichen, fassen zusammen und stellen Fragen. Sie wollen konsistente Informationen: Preise, Lieferzeiten und Bedingungen.
Handelnde Agenten. Sie füllen Formulare aus, planen einen Termin oder bestellen etwas. Sie wollen eine API, klare Grenzen und eine Identität.

Die erste Kategorie ist vor allem eine SEO-Frage. Die zweite eine Content-Frage. Die dritte eine Frage der Einrichtung, und darum geht es in den nächsten zwei Jahren.

Was deine Site braucht

Wenn ich mir ansehe, was in der Praxis geändert werden muss, komme ich auf sechs Punkte:

Eine einzige Quelle der Wahrheit. Preise, Lagerbestand und Lieferzeiten müssen dort stimmen, wo du sie verwaltest. Findet ein Agent widersprüchliche Informationen, wählt er die falsche oder gibt auf.
Klare Daten, die eine Maschine lesen kann. Strukturierte Daten und sauberes HTML helfen. Für die Google-Suche brauchst du keine speziellen KI-Dateien, das sagt Google selbst. Deine Site muss jedoch ohne JavaScript-Tricks verständlich sein.
Eine API, wo möglich. Muss ein Agent etwas über zehn Klicks tun? Dann biete es lieber als einen einzigen API-Aufruf an. Das ist schneller, günstiger und besser zu sichern.
Formulare, die gegen Chaos gewappnet sind. Denk an ein Limit für die Anzahl der Anfragen, Validierung und nötigenfalls eine Prüfung, ob der Besucher ein Mensch ist.
Einblick in deine Logs. Du willst wissen, welcher Verkehr von Menschen kommt und welcher von Agenten. Ohne diese Unterscheidung kannst du nichts steuern.
Eine einladende, aber begrenzte Vordertür. Wie beim Protokoll: erst schauen, dann Zugriff gewähren.
Und deine Analytics?

Das überrascht die meisten Teams. Deine Besucherzahlen sinken nicht, weil weniger Menschen kommen, sondern weil ein Agent statt zehn Menschen besucht. Deine Klickzahlen erzählen dann eine andere Geschichte als dein Umsatz.

Miss deshalb ab jetzt drei Dinge getrennt:

menschlicher Verkehr
Verweise aus KI
Agentenverkehr

Nicht weil die Zahlen jetzt schon groß sind, denn KI-Verkehr ist noch immer nur ein kleiner Teil deiner Besuche. Sondern weil du sonst in zwei Jahren nicht erklären kannst, wohin dein Verkehr gegangen ist.

Klein anfangen

Du musst daraus kein Projekt machen. Mach diese drei Dinge in diesem Monat:

Prüfe, ob deine Site KI-Suchbots nicht versehentlich blockiert.
Sorge dafür, dass Preise und Kontaktdaten an einem Ort stimmen und überall gleich sind.
Sieh in deinen Serverlogs, welche Agenten du bereits erhältst. Es sind meist mehr, als du denkst.

Der Rest folgt von selbst, wenn der Verkehr zunimmt. Wer jetzt die Basis in Ordnung hat, muss später nicht hetzen.

Fragen?

Du willst wissen, wie deine Website dasteht, wenn demnächst ein Agent statt eines Besuchers vorbeikommt? Nimm Kontakt auf, dann schaue ich kostenlos mit dir. 
