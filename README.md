# Dostupnost bydlení: Česko v evropském srovnání

Interaktivní datový dashboard (D3.js), který porovnává dostupnost bydlení v Česku s ostatními zeměmi EU a mezi českými kraji.

**Otevřít:** `index.html` (samostatný soubor, funguje offline; přes GitHub Pages i online).

## Obsah
1. Mapa Evropy se 14 ukazateli a žebříčkem zemí EU
2. Ceny vs. příjmy (index cen bydlení nominálně/reálně, poměr cena/příjem)
3. Náklady na bydlení a nájmy
4. Jak bydlíme (vlastnictví, přeplněnost, mladí u rodičů)
5. Česko podle krajů a okresů (ČSÚ), kalkulačka „kolik let mzdy stojí byt“
6. Seřaditelná tabulka, metodika a zdroje

## Zdroje dat
- **Eurostat:** prc_hpi_a, prc_hicp_aind, tipsho60, ilc_di03, ilc_lvho07a, ilc_lvho07c, ilc_mded01, ilc_lvho02, ilc_lvho03, ilc_lvho05a, ilc_lvps08, ilc_mdes06, prc_colc_rents
- **ČSÚ (data.csu.gov.cz):** CEN0402 (průměrné kupní ceny nemovitostí), MZDR (průměrné mzdy), USHV25 (bytová výstavba)
- **Hranice:** Eurostat GISCO NUTS 2024 přes [Nuts2json](https://github.com/eurostat/Nuts2json)

Data stažena 18. 12. 2026.

## Struktura
- `index.html` – hotový dashboard (D3 a data vložené přímo v souboru)
- `data/` – zpracovaná data (Eurostat `eu.json`, doplňky `manual.json`, ČSÚ `csu.json`)
- `scripts/` – šablona `template.html` a skripty v Pythonu pro přípravu dat a sestavení
