---
id: accident-report
title: Accident report
title_de: Unfallrapport
title_fr: Rapport d'accident
title_it: Rapporto d'incidente
stage: signal
supply: missing
schema_status: none
ambition_level: AL2
likely_issuer: Cantonal police (the pre-study mockup names FDJP and cantonal police)
issuer_type: cantonal
schema_refs: []
claims: [accident_date, accident_time, accident_type, main_cause, property_damage, number_of_objects, number_of_persons, inside_built_up_area, coordinates, municipality, postcode, locality, street, house_number, object.plate_country, object.plate_canton, object.plate_number, object.plate_suffix, object.plate_type, object.master_number, object.make, object.model_type, object.vehicle_kind, person.family_name, person.given_name, person.date_of_birth, person.sex, person.country_of_residence, person.nationality, person.injury_outcome]
used_by: []
demand_issues: []
created: 2026-10-30
updated: 2026-12-21
---

# Accident report

## What it attests

That the police recorded a road accident: when and where it happened, its
type and main cause, the vehicles and persons involved and the consequences
for each person.

## Issuer and mandate

The police record road accidents in the federal accident information system
under Art. 89i to 89n of the Road Traffic Act (SVG) and the Ordinance on the
Road Traffic Accident Information System (ISUV, SR 741.57). The ISUV annex
lists the data the system holds; the Federal Roads Office (FEDRO/ASTRA)
defines the recording form, the *Unfallaufnahmeprotokoll* (UAP) 2018, and its
instructions.

Open question: neither the SVG nor the ISUV provides for issuing the record to
the persons involved. Whether the police may issue it as a credential, and
which fields a person involved may receive about the other parties, is not
settled.

For accidents without the police, the parties often complete the European
accident statement, a form of the European insurance association (CEA) that
the TCS distributes in Switzerland. It is not a Swiss legal source and is cited
here for comparison only (EDITORIAL_POLICY.md, section 8).

## Claims (indicative)

From the UAP 2018 form and its instructions (*Instruktionen zum Ausfüllen des
Unfallaufnahmeprotokolls (UAP) 2018*), read on 19 December 2026. The German
field name and the section of the instructions are given in *Source*; *M*
marks a mandatory field, *Z* an additional field. The `object.` claims repeat
for each vehicle or other object on its own form sheet «Objekt», and the
`person.` claims for each driver, pedestrian and passenger (sheets «Objekt»
and «Mitfahrende»). The claim ids are this repository's: the UAP publishes no
element names.

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `accident_date` | date | Date of the accident | UAP «Unfalldatum», M, Ziff. 4.1 | |
| `accident_time` | time, hh:mm (00:01 to 23:59) | Time of the accident; estimated or reporting time where unknown | UAP «Unfallzeit», M, Ziff. 4.1 | |
| `accident_type` | code, UAP Anhang 1 (Unfalltypen) | Type of the accident | UAP «Unfalltyp», M, Ziff. 4.1 | |
| `main_cause` | code, UAP Anhang 2 (Ursachen und Hauptursachen) | Cause that mainly led to the accident | UAP «Hauptursache», M, Ziff. 4.1 | |
| `property_damage` | amount, CHF | Estimated total property damage to all objects and installations | UAP «Sachschaden», M, Ziff. 4.1 | |
| `number_of_objects` | integer | Number of objects involved (vehicles, pedestrians and others) | UAP «Objekte», M, Ziff. 4.2 | |
| `number_of_persons` | integer | Number of persons involved | UAP «Personen», M, Ziff. 4.2 | |
| `inside_built_up_area` | boolean | Accident inside the built-up area (Art. 1 para. 4 SSV) | UAP «innerorts» / «ausserorts», M, Ziff. 4.3 | |
| `coordinates` | point, Swiss national coordinates (E 2…, N 1…) | Point of collision | UAP «Koordinaten», M, Ziff. 4.3 | |
| `municipality` | string, official name per the Swiss official commune register | Municipality of the accident location | UAP «Gemeinde», Z, Ziff. 4.3 | |
| `postcode` | string | Postcode of the accident location | UAP «PLZ», Z, Ziff. 4.3 | |
| `locality` | string | Locality of the accident location | UAP «Ortschaft», Z, Ziff. 4.3 | |
| `street` | string | Street of the accident location | UAP «Strasse», Z, Ziff. 4.3 | |
| `house_number` | string | House number of the accident location | UAP «Haus-Nr.», Z, Ziff. 4.3 | |
| `object.plate_country` | code, UAP country list (Ziff. 7) | Country of registration of the vehicle | UAP «Kontrollschild – Land», M, Ziff. 5.2 | |
| `object.plate_canton` | code, canton abbreviation, or «M» for army vehicles | Canton of the Swiss plate | UAP «Kontrollschild – Kanton», M for Swiss plates, Ziff. 5.2 | |
| `object.plate_number` | string | Number of the Swiss plate | UAP «Kontrollschild – Nummer», M for Swiss plates, Ziff. 5.2 | |
| `object.plate_suffix` | code: K, Z, U, CD, CC, AT, T | Suffix of the plate number | UAP «Nr.-Zusatz», M for Swiss plates, Ziff. 5.2 | |
| `object.plate_type` | code, UAP Ziff. 5.2.1 | Type (colour) of the plate | UAP «Kontrollschild-Art (Farbe)», M for Swiss plates, Ziff. 5.2.1 | |
| `object.master_number` | string | Vehicle master number as in the vehicle registration document | UAP «Stamm-Nr.», M for Swiss plates, Ziff. 5.2 | |
| `object.make` | string | Vehicle make | UAP «Marke», Z, Ziff. 5.2 | |
| `object.model_type` | string | Vehicle type | UAP «Typ», Z, Ziff. 5.2 | |
| `object.vehicle_kind` | code, FAZ code (UAP Ziff. 8, per VTS) | Kind of vehicle | UAP «Fahrzeugart», Ziff. 5.2.2 | |
| `person.family_name` | string | Family name | UAP «Name», Z, Ziff. 5.3.6 and 6.2.2 | |
| `person.given_name` | string | Given name | UAP «Vorname», Z, Ziff. 5.3.6 and 6.2.2 | |
| `person.date_of_birth` | date | Date of birth | UAP «Geburtsdatum», M, Ziff. 5.3.7 and 6.2.3 | |
| `person.sex` | code, UAP Ziff. 5.3.8 | Sex | UAP «Geschlecht», M, Ziff. 5.3.8 and 6.2.4 | |
| `person.country_of_residence` | code, UAP country list (Ziff. 7); ZZZ for unknown | Country of residence | UAP «Wohnland», M, Ziff. 5.3.6 and 6.2.2 | |
| `person.nationality` | code, UAP country list (Ziff. 7); ZZZ for unknown | Nationality | UAP «Nationalität», M, Ziff. 5.3.6 and 6.2.2 | |
| `person.injury_outcome` | code, UAP Ziff. 5.3.9 (from «nicht verletzt» to «innert 30 Tagen gestorben») | Consequence of the accident for the person | UAP «Unfallfolgen», M, Ziff. 5.3.9 and 6.2.5 | |

Not claims: the account of the accident («Unfallhergang (Bericht)», Ziff.
4.13) is a verbal description written to cantonal instructions, and the
accident sketch (Ziff. 4.14) is a drawing. A credential can refer to the
police file that holds them, but neither is a data element.

The UAP holds further coded fields that are not listed here: road and
location conditions (Ziff. 4.4 to 4.12), the driving licence, alcohol and
drug findings (Ziff. 5.3.2 to 5.3.5) and injuries (Ziff. 5.3.12). Which of
them a holder credential may contain is part of the open question above.

These claims are indicative. The authoritative schema is defined in I14Y, eCH or
a sectoral repository, not here.

## Schema and semantic references

Not published on [I14Y](https://www.i14y.admin.ch/) (checked 2026-12-19). No
eCH standard for accident data was found. The UAP form and its instructions
define the fields and code lists of the police record; they are a recording
form, not a credential schema.

## Supply status

`missing`: no issuer known. It appears on the pre-study's gap-board mockup as an open request (illustrative score 78).

## Demand

Listed by [insurance evidence by claim type](https://github.com/DIDAS-swiss/use-case-repository/issues/73) (checked 2026-12-21). [Motor vehicle claims processing](https://github.com/DIDAS-swiss/use-case-repository/issues/83) was narrowed to the repair assessment and no longer presents it.

## Sources

- [Verordnung über das Informationssystem Strassenverkehrsunfälle (ISUV), SR 741.57](https://www.fedlex.admin.ch/eli/cc/2018/782/de), Anhang (Erfassungssystem), version of 1 June 2025
- [Unfallaufnahmeprotokoll 2018](https://www.astra.admin.ch/dam/de/sd-web/m2uy7-9GIzef/Unfallaufnahmeprotokoll%202018.pdf), FEDRO (ASTRA)
- [Instruktionen zum Ausfüllen des Unfallaufnahmeprotokolls (UAP) 2018](https://www.astra.admin.ch/dam/de/sd-web/-jsHshc8cS87/Instruktionen%20zum%20Ausf%C3%BCllen%20des%20Unfallaufnahmeprotokolls%20(UAP).pdf), FEDRO (ASTRA)
- [UAP, Anhang 1: Unfalltypen](https://www.astra.admin.ch/dam/de/sd-web/uXyxq2L5APBS/instruktionen_zumausfuellendesunfallaufnahmeprotokollsuapanhang1.pdf) and [Anhang 2: Ursachen und Hauptursachen](https://www.astra.admin.ch/dam/de/sd-web/uYz3KdwHdC2e/Instruktionen%20zum%20Ausf%C3%BCllen%20des%20Unfallaufnahmeprotokolls%20(UAP)_Anhang2.pdf), FEDRO (ASTRA)
- [Europäisches Unfallprotokoll](https://www.tcs.ch/de/camping-reisen/reiseinformationen/wissenswertes/reisetipps/unfallprotokoll-europa.php), TCS (comparison only)
- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
