---
id: debt-enforcement-extract
title: Debt enforcement register extract
title_de: Betreibungsregisterauszug
title_fr: Extrait du registre des poursuites
title_it: Estratto del registro delle esecuzioni
stage: signal
supply: emerging
schema_status: emerging   # eSchKG message schema; not on I14Y
ambition_level: AL2
likely_issuer: Cantonal or regional debt enforcement office (Betreibungsamt)
issuer_type: cantonal
schema_refs: ["https://www.eschkg.ch/wp-content/uploads/2019/08/eSchKG_2.2.01.xsd"]
claims: [officeData, subject, findings.serial, findings.dateIssued, collection.caseNumber, collection.collectionDate, collection.amount, collection.creditor, collection.representative, collection.status, COLfromSeizure.caseNumber, COLfromSeizure.issuingDate, COLfromSeizure.amount, COLfromSeizure.creditor, COLfromSeizure.article, bankruptcy.opening, bankruptcy.closing, bankruptcy.statusInfo]
used_by: []
demand_issues: []
created: 2026-10-30
updated: 2026-12-21
---

# Debt enforcement register extract

## What it attests

Whether debt enforcement proceedings or loss certificates are registered against a person. It replaces the paper extract used for creditworthiness checks.

## Issuer and mandate

The debt enforcement office competent for the person's place of residence keeps the register, under the Debt Enforcement and Bankruptcy Act (SchKG).

## Claims (indicative)

The content of the extract is set by the federal directive *Weisung der
Dienststelle Oberaufsicht SchKG Nr. 4 (Betreibungsauszug)* of 2016. The
electronic form is the debt record message (`DR`, *Betreibungsauskunft*) of
the eSchKG standard 2.2.01, which the EJPD ordinance SR 281.112.1 makes
binding for electronic exchange; the claims below follow its XML Schema
(`DrType`), read on 19 December 2026. The ids are the schema's element and
attribute names. `collection.` claims repeat for each debt collection of the
last five years, `COLfromSeizure.` claims for each unpaid loss certificate
from a seizure of the last twenty years, and `bankruptcy.` claims for each
bankruptcy of the last five years (Weisung Nr. 4 Ziff. 7, 9 and 10).

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `officeData` | structure, eSchKG `officeType` | Debt enforcement office that issues the extract | eSchKG 2.2.01 `DrType` `officeData`; Weisung Nr. 4 Ziff. 6 | |
| `subject` | structure, eSchKG `particularType` (person or company) with `addressType` | Person the extract is about, with address | eSchKG 2.2.01 `DrType` `subject`; Weisung Nr. 4 Ziff. 6 | |
| `findings.serial` | token, 1 to 16 characters | Serial number of the extract | eSchKG 2.2.01 `DrType` `findings/@serial` | |
| `findings.dateIssued` | date | Date the extract was issued | eSchKG 2.2.01 `DrType` `findings/@dateIssued`; Weisung Nr. 4 Ziff. 6 «Datum der Ausfertigung» | |
| `collection.caseNumber` | token, 1 to 16 characters | Official number of the debt collection | eSchKG 2.2.01 `DrType` `collection/caseNumber` | |
| `collection.collectionDate` | date | Date of the debt collection | eSchKG 2.2.01 `DrType` `collection/collectionDate`; Weisung Nr. 4 Ziff. 7 | |
| `collection.amount` | amount, decimal with 2 fraction digits, greater than 0 | Total amount of the collection | eSchKG 2.2.01 `DrType` `collection/amount`; Weisung Nr. 4 Ziff. 7 «Forderungsbetrag» | |
| `collection.creditor` | structure, eSchKG `particularType` (person or company), optional `addressType` | Creditor | eSchKG 2.2.01 `DrType` `collection/creditor`; Weisung Nr. 4 Ziff. 7 | |
| `collection.representative` | structure, eSchKG `particularType` with `addressType`; optional | Creditor's representative | eSchKG 2.2.01 `DrType` `collection/representative`; Weisung Nr. 4 Ziff. 7 | |
| `collection.status` | code, eSchKG `DrStatusType` (101 to 801) | Current status of the debt collection | eSchKG 2.2.01 `DrType` `collection/status`; Weisung Nr. 4 Ziff. 7 «aktuellen Standes» | |
| `COLfromSeizure.caseNumber` | token, 1 to 16 characters | Official number of the debt collection that led to the loss certificate | eSchKG 2.2.01 `DrType` `COLfromSeizure/caseNumber` | |
| `COLfromSeizure.issuingDate` | date | Date the loss certificate was issued | eSchKG 2.2.01 `DrType` `COLfromSeizure/issuingDate`; Weisung Nr. 4 Ziff. 9 | |
| `COLfromSeizure.amount` | amount, decimal with 2 fraction digits, greater than 0 | Loss amount | eSchKG 2.2.01 `DrType` `COLfromSeizure/amount` | |
| `COLfromSeizure.creditor` | structure, eSchKG `particularType` (person or company), optional `addressType` | Creditor | eSchKG 2.2.01 `DrType` `COLfromSeizure/creditor` | |
| `COLfromSeizure.article` | code: 115 or 149 | Kind of loss certificate: SchKG Art. 115 or Art. 149 | eSchKG 2.2.01 `DrType` `COLfromSeizure/article` | |
| `bankruptcy.opening` | date | Date the bankruptcy was opened | eSchKG 2.2.01 `DrType` `bankruptcy/opening`; Weisung Nr. 4 Ziff. 10 | |
| `bankruptcy.closing` | date; optional | Date the bankruptcy was closed, if closed | eSchKG 2.2.01 `DrType` `bankruptcy/closing`; Weisung Nr. 4 Ziff. 10 | |
| `bankruptcy.statusInfo` | string, up to 60 characters | Status of the bankruptcy as text | eSchKG 2.2.01 `DrType` `bankruptcy/statusInfo` | |

The schema has no element for the number of open proceedings or for "no
proceedings". Whether a collection is open follows from `collection.status`;
a minimised credential that states only that would need its own definition,
which no source provides.

These claims are indicative. The authoritative schema is defined in I14Y, eCH or
a sectoral repository, not here.

## Schema and semantic references

Not published on [I14Y](https://www.i14y.admin.ch/) (checked 2026-12-19). The
eSchKG 2.2.01 [XML Schema](https://www.eschkg.ch/wp-content/uploads/2019/08/eSchKG_2.2.01.xsd)
and its [handbook](https://www.eschkg.ch/wp-content/uploads/2022/07/eSchKG_2.2.01_Juni_2022_DE.pdf)
(section 2.8, status codes in section 3.15) define the debt record message. It
is a message between offices and inquirers, not a credential schema; eSchKG is
not an eCH standard.

## Supply status

`emerging`: the pre-study's illustrative mapping shows it with a cantonal issuer. No production issuance is confirmed in this repository yet. A minimised form, such as "no open proceedings", is an open question (see *Claims*).

## Demand

Listed by [consumer credit application](https://github.com/DIDAS-swiss/use-case-repository/issues/18), [instalment-credit decision](https://github.com/DIDAS-swiss/use-case-repository/issues/21), [debt-enforcement extract for a decision](https://github.com/DIDAS-swiss/use-case-repository/issues/39), [public tender](https://github.com/DIDAS-swiss/use-case-repository/issues/99) and [vehicle leasing](https://github.com/DIDAS-swiss/use-case-repository/issues/123) (checked 2026-12-21).

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
- [Weisung der Dienststelle Oberaufsicht SchKG Nr. 4 (Betreibungsauszug)](https://www.bj.admin.ch/dam/de/sd-web/owdcoxbzJ7Vw/weisung-4.pdf), Federal Office of Justice, in force since 1 June 2016
- [eSchKG 2.2.01 XML Schema](https://www.eschkg.ch/wp-content/uploads/2019/08/eSchKG_2.2.01.xsd) and [Handbuch eSchKG 2.2.01](https://www.eschkg.ch/wp-content/uploads/2022/07/eSchKG_2.2.01_Juni_2022_DE.pdf), June 2022
