# BoomkampOnline.NL — projectafspraken

## Stack
- Statische one-pager index.html (inline CSS) + main.js + content.json
  (nl/en/de, NL is master) + page-i18n.js + sw.js (service worker).
- Jekyll blog (_posts, _layouts/post.html, blog/). Gehost op GitHub Pages
  (native build vanaf main). Repo: paulnl/boomkamponline.nl.
- Lokale build: export GEM_HOME="$PWD/vendor/bundle/ruby/3.3.0"
  GEM_PATH="$PWD/vendor/bundle/ruby/3.3.0" PATH="$PWD/vendor/bundle/ruby/3.3.0/bin:$PATH"
  daarna: ruby -S jekyll build. Gemfile.lock niet committen; herstel met git restore.

## Aanbod en teksten (niet zelf wijzigen zonder opdracht)
- Kernbelofte: "Geen aanvraag meer kwijt." Websiteformulier -> n8n -> klantenlijst
  (NocoBase) -> melding op telefoon.
- Pakket: "vanaf € 499" eenmalig voor inrichting, "€ 39 per maand" beheer (optioneel).
- Overige klussen: "vast tarief na een kort gesprek". Geen vaste prijslijsten of
  Basic/Standard/Premium-tabellen. Geen dollarprijzen.
- Reactietijd overal: "binnen 24 uur op werkdagen". Nergens "binnen één werkdag".
- Hero-subtekst: "Vast tarief na een kort gesprek, binnen een week klaar."

## Structuur en navigatie
- Eén menu en één footer op alle pagina's: Diensten | Zo werkt het | Resultaten |
  Over mij | Blog | Contact. Bron: _data/nav.yml, rendering via _includes/header.html
  en _includes/footer.html. Homepage gebruikt lokale ankers (#diensten, #aanpak,
  #referenties, #over-mij, #contact); andere pagina's absolute (/#...). Nooit een
  afwijkend menu per pagina maken.
- Sectie Diensten heeft id="diensten" (met verborgen alias id="ook-hulp-bij").
  De 4 dienstenkaarten hebben GEEN links of pijltjes.
- Verwijderde pagina's (redirect-stubs, niet opnieuw aanmaken): /over/ -> /#over-mij,
  /contact/ -> /#contact, /services/ en /services/* en /service/ -> /#diensten.
- /work/ bestaat als pagina met cases: groepen "Klantwerk" en "Eigen projecten".
  Case-inhoud alleen wijzigen op opdracht.
- Vaste header (68px): ankerdoelen hebben scroll-margin-top: 88px.

## Veiligheid
- Contactformulier (#contact-form), WEBHOOK_URL en de formulierlogica in main.js
  NIET aanraken zonder uitdrukkelijke opdracht. Na elke wijziging aan index.html of
  main.js: laat zien dat het formulier-HTML en de webhook ongewijzigd zijn.
- Bij wijziging van content.json, main.js, page-i18n.js of sw.js: verhoog de
  cache-naam in sw.js (boomkamp-vN) en de ?v=N bij content.json/main.js/page-i18n.js.
- Elke tekst in content.json in nl, en, de tegelijk bijwerken.

## Werkwijze
- Werk op een aparte branch; mergen/pushen naar main alleen na mijn akkoord.
- Commit alleen bronbestanden. Nooit: _site/, vendor/, Gemfile.lock,
  alle-blogartikelen.md, n8n-blog-*.json.
- Push naar GitHub: de deploy-key is alleen-lezen. Gebruik de gh-credential via een
  expliciete https-URL met GIT_CONFIG_GLOBAL=/dev/null. Toon nooit een token.
- Bij structuurwijzigingen eerst een read-only audit (tabel van pagina's, menu,
  footer, formulieren), dan pas aanpassen. Rapporteer wat niet gecontroleerd kon worden.
