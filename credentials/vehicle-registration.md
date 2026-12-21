---
id: vehicle-registration
title: Vehicle registration
title_de: Fahrzeugausweis
title_fr: Permis de circulation
title_it: Licenza di circolazione
stage: signal
supply: missing
schema_status: none
ambition_level: AL2
likely_issuer: Cantonal road traffic office (Strassenverkehrsamt); federal coordination by FEDRO (ASTRA)
issuer_type: cantonal
schema_refs: []
claims: [master_number, vin, type_approval_number, make_and_type, vehicle_kind, body_type, colour, date_of_first_registration, number_of_seats, total_weight, kerb_weight, cubic_capacity, power_kw, plate, plate_type, holder_person_type, holder_name, holder_address, holder_date_of_birth, holder_place_of_origin_or_birth, holder_nationality, holder_sex, holder_language]
used_by: []
demand_issues: []
created: 2026-10-30
updated: 2026-12-21
---

# Vehicle registration

## What it attests

That a vehicle is registered for road traffic, to which holder, under which plate. It is the digital counterpart of the vehicle registration document.

## Issuer and mandate

The cantonal road traffic offices register vehicles under the Road Traffic Act (SVG). The federal vehicle register is run by the Federal Roads Office (FEDRO/ASTRA).

## Claims (indicative)

No published list of the fields of the vehicle registration document was
found: FEDRO's former instructions for the registration and inspection forms
are no longer online (checked 2026-12-19). The claims below are the data
elements of the federal vehicle register (IVZ) that the law names one by one:
the Ordinance on the Vehicle Registration Information System (IVZV, SR 741.58),
Annex 1, and the IVZ data that the register returns to the insurer under the
Traffic Insurance Ordinance (VVV, SR 741.31), Annex 1 A Ziff. 3. Neither
defines data types; *Type* says so where no other source does. The ids are this
repository's.

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `master_number` | string, 9 digits, the last a check digit (weights 3,2,7,6,5,4,3,2, modulo 11) | Vehicle master number in the IVZ | IVZV Anhang 1 Ziff. 11 «Stammnummer»; format: FEDRO, *Informationsprodukte Fahrzeugdaten*, section 3.3 | |
| `vin` | not defined in the source | Vehicle identification (chassis) number | IVZV Anhang 1 Ziff. 11 «Fahrgestellnummer» | |
| `type_approval_number` | not defined in the source | Number of the whole-vehicle or type approval | IVZV Anhang 1 Ziff. 13 «Nummer der Gesamtgenehmigung oder der Typengenehmigung» | |
| `make_and_type` | not defined in the source | Make and type; the VVV names them as one field | VVV Anhang 1 A Ziff. 3 «Marke/Typ» | |
| `vehicle_kind` | not defined in the source | Kind of vehicle (VTS Art. 10 to 22) | VVV Anhang 1 A Ziff. 3 «Fahrzeugart» | |
| `body_type` | not defined in the source | Body type | VVV Anhang 1 A Ziff. 3 «Karosserieform» | |
| `colour` | not defined in the source | Vehicle colour | VVV Anhang 1 A Ziff. 3 «Fahrzeugfarbe» | |
| `date_of_first_registration` | date | Date the vehicle was first registered | VVV Anhang 1 A Ziff. 3 «Datum der ersten Inverkehrsetzung» | |
| `number_of_seats` | integer | Number of seats | VVV Anhang 1 A Ziff. 3 «Anzahl Plätze» | |
| `total_weight` | not defined in the source | Total weight | VVV Anhang 1 A Ziff. 3 «Gesamtgewicht» | |
| `kerb_weight` | not defined in the source | Kerb weight | VVV Anhang 1 A Ziff. 3 «Leergewicht» | |
| `cubic_capacity` | not defined in the source | Engine displacement | VVV Anhang 1 A Ziff. 3 «Hubraum» | |
| `power_kw` | number, kW | Engine power | VVV Anhang 1 A Ziff. 3 «Leistung Kilowatt» | |
| `plate` | not defined in the source | Licence plate | IVZV Anhang 1 Ziff. 31 «Kontrollschildidentifikation»; VVV Anhang 1 A Ziff. 3 «Kontrollschild» | |
| `plate_type` | not defined in the source | Kind of plate | VVV Anhang 1 A Ziff. 3 «Schildart» | |
| `holder_person_type` | not defined in the source | Kind of person of the holder | IVZV Anhang 1 Ziff. 22 «Personenart» | |
| `holder_name` | not defined in the source | Name or company name of the holder | IVZV Anhang 1 Ziff. 22 «Name oder Firma» | |
| `holder_address` | not defined in the source | Address of the holder | IVZV Anhang 1 Ziff. 22 «Adresse» | |
| `holder_date_of_birth` | date | Date of birth of the holder | IVZV Anhang 1 Ziff. 22 «Geburtsdatum» | |
| `holder_place_of_origin_or_birth` | not defined in the source | Place of origin, or place of birth, of the holder | IVZV Anhang 1 Ziff. 22 «Heimatort oder Geburtsort» | |
| `holder_nationality` | not defined in the source | Nationality of the holder | IVZV Anhang 1 Ziff. 22 «Nationalität» | |
| `holder_sex` | not defined in the source | Sex of the holder | IVZV Anhang 1 Ziff. 22 «Geschlecht» | |
| `holder_language` | not defined in the source | Language of the holder | IVZV Anhang 1 Ziff. 22 «Sprache» | |

The IVZV names further data only as groups («Fahrzeugausweisdaten»,
«Technische Daten», «Versicherungsdaten»); they are not listed here. Where
several persons hold a vehicle, one of them is entered as holder (VZV Art. 78
para. 1bis).

These claims are indicative. The authoritative schema is defined in I14Y, eCH or
a sectoral repository, not here.

## Schema and semantic references

Not published on [I14Y](https://www.i14y.admin.ch/) (checked 2026-12-19). The swiyu credential issuer of the road traffic offices lists only the driving licence and the learner's permit (Credential Issuer Metadata, read 2026-12-19). Once a
schema is published there, set `i14y_dataset` and `i14y_id` and the schema is
federated into this repository.

## Supply status

`missing`: no issuer known. It appears on the pre-study's gap-board mockup as an open request (illustrative score 94, "blocks 2 use cases").

## Demand

Listed by [vehicle registration document](https://github.com/DIDAS-swiss/use-case-repository/issues/42), [fleet management](https://github.com/DIDAS-swiss/use-case-repository/issues/63) and [provisional registration](https://github.com/DIDAS-swiss/use-case-repository/issues/98) (checked 2026-12-21). [Vehicle leasing](https://github.com/DIDAS-swiss/use-case-repository/issues/123) and [motor vehicle claims processing](https://github.com/DIDAS-swiss/use-case-repository/issues/83) no longer present it: leasing treats registration as a separate process, and the claims entry was narrowed to the repair assessment.

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
- [Verordnung über das Informationssystem Verkehrszulassung (IVZV), SR 741.58](https://www.fedlex.admin.ch/eli/cc/2018/783/de), Anhang 1, version of 1 January 2026
- [Verkehrsversicherungsverordnung (VVV), SR 741.31](https://www.fedlex.admin.ch/eli/cc/1959/1271_1321_1317/de), Anhang 1, version of 1 January 2026
- [Verkehrszulassungsverordnung (VZV), SR 741.51](https://www.fedlex.admin.ch/eli/cc/1976/2423_2423_2423/de), Art. 78, version of 1 January 2026
- [Übersicht Informationsprodukte Fahrzeugdaten](https://www.astra.admin.ch/dam/de/sd-web/BakiDqfaJMx8/01%20%C3%9Cbersicht%20Informationsprodukte%20Fahrzeugdaten-20260701.pdf), FEDRO (ASTRA), 1 July 2026
- [Credential Issuer Metadata](https://vz-api.astra.admin.ch/public/issuer/oid4vci/.well-known/openid-credential-issuer), road traffic offices' swiyu issuer, read 2026-12-19
