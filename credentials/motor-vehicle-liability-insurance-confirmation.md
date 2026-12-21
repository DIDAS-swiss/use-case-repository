---
id: motor-vehicle-liability-insurance-confirmation
title: Motor vehicle liability insurance confirmation
title_de: Versicherungsnachweis Motorfahrzeug-Haftpflicht
title_fr: Attestation d'assurance responsabilité civile véhicule
title_it: Attestato d'assicurazione responsabilità civile veicoli
stage: signal
supply: missing
schema_status: none
ambition_level: AL3
likely_issuer: Motor vehicle liability insurers; schema coordination by the Swiss Insurance Association (SVV)
issuer_type: private
schema_refs: []
claims: [certificate_number, plate, vehicle_kind, make_and_type, vin, master_number, special_conditions, valid_from, valid_until, registration_reason, holder_family_name, holder_given_name, holder_date_of_birth, holder_home_country, holder_address, driver_family_name, driver_given_name, driver_residence, vehicle_location, insurer_name, insurer_code, insurer_address, insurance_reference_number, plate_type, number_of_seats, policy_number]
used_by: []
demand_issues: []
created: 2026-10-30
updated: 2026-12-21
---

# Motor vehicle liability insurance confirmation

## What it attests

That a vehicle is covered by the mandatory motor vehicle liability insurance, by which insurer, under which policy and for which period.

## Issuer and mandate

Insurers issue the cover. Liability insurance is mandatory under the Road Traffic Act (SVG). The insurance certificate must be issued electronically and transmitted by the insurer to the federal vehicle register (VVV Art. 4 para. 3); the vehicle registration document is issued only once it is there (VZV Art. 74 para. 1). A shared schema would need sector coordination, for example through the SVV.

## Claims (indicative)

The Traffic Insurance Ordinance (VVV, SR 741.31), Annex 1 A Ziff. 1, lists the
data fields the certificate must contain; Ziff. 2 adds the policy number among
the fields the insurer transmits to the federal vehicle register. The annex
defines no data types; *Type* says so where the field name does not. Where the
annex names several fields in one line («Name, Vorname, Geburtsdatum,
Heimatstaat und Adresse des Halters»), each is a claim of its own. The ids are
this repository's.

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `certificate_number` | not defined in the source | Number of the insurance certificate | VVV Anhang 1 A Ziff. 1 «Versicherungsnachweisnummer» | |
| `plate` | not defined in the source | Licence plate | VVV Anhang 1 A Ziff. 1 «Kontrollschild» | |
| `vehicle_kind` | not defined in the source | Kind of vehicle | VVV Anhang 1 A Ziff. 1 «Fahrzeugart» | |
| `make_and_type` | not defined in the source | Make and type; the VVV names them as one field | VVV Anhang 1 A Ziff. 1 «Fabrikmarke/Typ» | |
| `vin` | not defined in the source | Vehicle identification (chassis) number | VVV Anhang 1 A Ziff. 1 «Fahrgestellnummer» | |
| `master_number` | string, 9 digits with a check digit (FEDRO, *Informationsprodukte Fahrzeugdaten*, section 3.3) | Vehicle master number | VVV Anhang 1 A Ziff. 1 «Stammnummer» | |
| `special_conditions` | not defined in the source | Special conditions of the cover | VVV Anhang 1 A Ziff. 1 «Besondere Verhältnisse» | |
| `valid_from` | date | Day the cover begins (VVV Art. 4 para. 1) | VVV Anhang 1 A Ziff. 1 «Datum des Beginns der Gültigkeit» | |
| `valid_until` | date | End date of a time-limited certificate | VVV Anhang 1 A Ziff. 1 «Befristungsdatum» | |
| `registration_reason` | not defined in the source | Reason for putting the vehicle into service | VVV Anhang 1 A Ziff. 1 «Grund der Inverkehrsetzung» | |
| `holder_family_name` | not defined in the source | Family name of the holder | VVV Anhang 1 A Ziff. 1 «Name … des Halters» | |
| `holder_given_name` | not defined in the source | Given name of the holder | VVV Anhang 1 A Ziff. 1 «Vorname … des Halters» | |
| `holder_date_of_birth` | date | Date of birth of the holder | VVV Anhang 1 A Ziff. 1 «Geburtsdatum … des Halters» | |
| `holder_home_country` | not defined in the source | Home country of the holder | VVV Anhang 1 A Ziff. 1 «Heimatstaat … des Halters» | |
| `holder_address` | not defined in the source | Address of the holder | VVV Anhang 1 A Ziff. 1 «Adresse des Halters» | |
| `driver_family_name` | not defined in the source | Family name of the driver | VVV Anhang 1 A Ziff. 1 «Name … des Lenkers» | |
| `driver_given_name` | not defined in the source | Given name of the driver | VVV Anhang 1 A Ziff. 1 «Vorname … des Lenkers» | |
| `driver_residence` | not defined in the source | Place of residence of the driver | VVV Anhang 1 A Ziff. 1 «Wohnort des Lenkers» | |
| `vehicle_location` | not defined in the source | Location where the vehicle is kept | VVV Anhang 1 A Ziff. 1 «Standort des Fahrzeuges» | |
| `insurer_name` | not defined in the source | Name of the insurer | VVV Anhang 1 A Ziff. 1 «Name … des Versicherers» | |
| `insurer_code` | not defined in the source; no published code list found | Code of the insurer | VVV Anhang 1 A Ziff. 1 «Code … des Versicherers» | |
| `insurer_address` | not defined in the source | Address of the insurer | VVV Anhang 1 A Ziff. 1 «Adresse des Versicherers» | |
| `insurance_reference_number` | not defined in the source | Insurance reference number | VVV Anhang 1 A Ziff. 1 «Versicherungsreferenznummer» | |
| `plate_type` | not defined in the source | Kind of plate | VVV Anhang 1 A Ziff. 1 «Schildart» | |
| `number_of_seats` | integer | Number of seats | VVV Anhang 1 A Ziff. 1 «Anzahl Plätze» | |
| `policy_number` | not defined in the source | Policy number | VVV Anhang 1 A Ziff. 2 «Police-Nummer» (transmitted by the insurer) | |

No published message format for the electronic transmission to the register
and no list of insurer codes was found (checked 2026-12-19).

These claims are indicative. The authoritative schema is defined in I14Y, eCH or
a sectoral repository, not here.

## Schema and semantic references

Not published on [I14Y](https://www.i14y.admin.ch/) (checked 2026-12-19). Once a
schema is published there, set `i14y_dataset` and `i14y_id` and the schema is
federated into this repository.

## Supply status

`missing`: no issuer known. It appears on the pre-study's gap-board mockup as an open request (illustrative score 88, "blocks 2 use cases"). Today insurers already transmit cover electronically to the road traffic offices; whether that becomes a holder credential is open.

## Demand

No open use case lists it (checked 2026-12-21). [Vehicle leasing](https://github.com/DIDAS-swiss/use-case-repository/issues/123) treats insurance as a separate process, in which the insurer sends the certificate to the federal registration system (VVV Art. 4 Abs. 3), and [motor vehicle claims processing](https://github.com/DIDAS-swiss/use-case-repository/issues/83) was narrowed to the repair assessment.

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
- [Verkehrsversicherungsverordnung (VVV), SR 741.31](https://www.fedlex.admin.ch/eli/cc/1959/1271_1321_1317/de), Art. 4 and Anhang 1, version of 1 January 2026
- [Verkehrszulassungsverordnung (VZV), SR 741.51](https://www.fedlex.admin.ch/eli/cc/1976/2423_2423_2423/de), Art. 74, version of 1 January 2026
