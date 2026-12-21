---
id: salary-employment-confirmation
title: Salary and employment confirmation
title_de: Lohn- und Arbeitsbestätigung
title_fr: Attestation de salaire et d'emploi
title_it: Attestazione di salario e d'impiego
stage: signal
supply: missing
schema_status: none
ambition_level: AL3
likely_issuer: Employer, with schema coordination by a sector body (the pre-study mockup names an eCH working group, SAV and SGV)
issuer_type: private
schema_refs: []
claims: [HR-RC-Name, UID-BFS, EntryDate, WithdrawalDate, ActivityRate, Contract, Period, Income, GrossIncome, NetIncome]
used_by: []
demand_issues: []
created: 2026-10-30
updated: 2026-12-21
---

# Salary and employment confirmation

## What it attests

That a person is employed by an employer, in which capacity, and with which income or income band.

## Issuer and mandate

The employer holds the data. A shared schema needs sector coordination, so that thousands of employers issue the same credential.

## Claims (indicative)

No document defines a salary and employment confirmation as such. The claims
below are data elements of two sources that define the facts the use case
needs: the salary certificate (*Lohnausweis*, form 11 of the Swiss Tax
Conference and the Federal Tax Administration, with its binding guidance valid
from 1 January 2026), and the Swissdec payroll standard ELM 6.0.1 (issue of
25 November 2026), which carries the salary certificate and the employment
data in XML. The ids are the ELM element names; *Source* gives the ELM table
and the field of the salary certificate.

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `HR-RC-Name` | string | Full name of the employer as a legal entity, as in the UID register | Swissdec ELM 6.0.1, Tabelle 4.3 (CompanyDescription); Lohnausweis field I | |
| `UID-BFS` | string, pattern `CHE-[0-9]{3}.[0-9]{3}.[0-9]{3}` with a modulo-11 check digit (ELM `UID-BFSType`) | Enterprise identification number (UID) of the employer | Swissdec ELM 6.0.1, Tabelle 4.3 (CompanyDescription) | |
| `EntryDate` | date | Date of entry into the company | Swissdec ELM 6.0.1, Tabelle 7.4 (Work) | |
| `WithdrawalDate` | date; left out where no exit date is known | Date of exit from the company | Swissdec ELM 6.0.1, Tabelle 7.4 (Work) | |
| `ActivityRate` | percentage | Individually agreed activity rate | Swissdec ELM 6.0.1, section 7.4.1 (WorkingTime, Steady) | |
| `Contract` | code, ELM `EmploymentMonthlyContractType` (e.g. `indefiniteSalaryMth`, `fixedSalaryMth`, `apprentice`) | Kind of contract for monthly salary: permanent, fixed-term, apprenticeship and others | Swissdec ELM 6.0.1, Tabelle 12.14 (statistics, Monthly) | |
| `Period` | structure, ELM `TimePeriodType` (from, until: date) | Employment period the salary certificate covers | Swissdec ELM 6.0.1, section 9.2 (SalaryDeclaration); Lohnausweis field E | |
| `Income` | amount, ELM `SalaryAmountType` (decimal, 2 fraction digits) | Salary | Swissdec ELM 6.0.1, section 9.2; Lohnausweis field 1 | |
| `GrossIncome` | amount, ELM `SalaryAmountType` | Total gross salary | Swissdec ELM 6.0.1, section 9.2; Lohnausweis field 8 | |
| `NetIncome` | amount, ELM `SalaryAmountType` | Net salary | Swissdec ELM 6.0.1, section 9.2; Lohnausweis field 11 | |

The pre-study's mockup names an income band instead of the exact salary. No
source defines an income band, so it is not listed. Whether a credential gives
the salary or only a derived statement is an open question for the use case.

The unemployment insurance employer certificate (form 10006, SECO) holds
further employment facts, such as the form of employment, the contractual
weekly hours and who gave notice, as form fields without data types.

These claims are indicative. The authoritative schema is defined in I14Y, eCH or
a sectoral repository, not here.

## Schema and semantic references

Not published on [I14Y](https://www.i14y.admin.ch/) (checked 2026-12-19). The
Swissdec ELM standard defines the payroll data that employers transmit to
authorities and insurers (salary certificate schema `SalaryDeclaration.xsd`,
section 9.2). It is a transmission standard, not a credential schema. The eCH
standard for enterprise identification, eCH-0097, is repealed.

## Supply status

`missing`: no issuer known. It appears on the pre-study's gap-board mockup as an open credential request with target 2027 (illustrative).

## Demand

Listed by [consumer credit application](https://github.com/DIDAS-swiss/use-case-repository/issues/18), [instalment-credit decision](https://github.com/DIDAS-swiss/use-case-repository/issues/21), [childcare voucher](https://github.com/DIDAS-swiss/use-case-repository/issues/26) and [vehicle leasing](https://github.com/DIDAS-swiss/use-case-repository/issues/123) (checked 2026-12-21).

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
- [Wegleitung zum Ausfüllen des Lohnausweises bzw. der Rentenbescheinigung (Formular 11)](https://www.estv.admin.ch/dam/de/sd-web/afP1GDFr8gE3/dbst-form-lohna-wegleitung-2026-de.pdf), SSK and ESTV, valid from 1 January 2026
- [Richtlinien für Lohndatenverarbeitung Lohnstandard-CH (ELM), Version 6.0.1](https://www.swissdec.ch/documents/content/9c6OuJEcQHyR9vlDSC9eHwo3fd), Swissdec, 25 November 2026
- [Arbeitgeberbescheinigung (form 10006)](https://arbeit.swiss/api/media/fileservice/sdweb-docs-prod-arbeitswiss-files/files/2026/10/05/5968c83d-6ab6-4dc8-ba21-9639173b4991.pdf), unemployment insurance, version 02-2025
