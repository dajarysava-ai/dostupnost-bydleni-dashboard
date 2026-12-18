# Dostupnost bydlení: Česko v evropském srovnání

Interaktivní datový dashboard (D3.js), který porovnává dostupnost bydlení v Česku s ostatními zeměmi EU a mezi českými kraji.

**Otevřít:** https://dajarysava-ai.github.io/dostupnost-bydleni-dashboard/

**Přístup jen po přihlášení.** Přihlašování obstarává Supabase Auth (e-mail + heslo, registrace je vypnutá, účty zakládá správkyně v Supabase → Authentication → Users). Data a mapové hranice nejsou v tomto repozitáři: dashboard si je po přihlášení načte z tabulky `dashboard_data` v Supabase, kterou chrání Row Level Security (čtení jen pro přihlášené).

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
- `index.html` – dashboard s přihlašovací obrazovkou (D3 vložené v souboru, data ze Supabase)
- `supabase.js` – knihovna supabase-js 2.119.2 (UMD, připnutá verze)
- `scripts/` – šablony `template.html` (původní verze s vloženými daty) a `template_auth.html` (verze s přihlášením), skripty v Pythonu pro přípravu dat a sestavení (`build_auth.py`)

V kódu je jen veřejný *publishable* klíč Supabase, který je bezpečné mít v prohlížeči; přístup k datům řídí RLS politika `to authenticated`.
