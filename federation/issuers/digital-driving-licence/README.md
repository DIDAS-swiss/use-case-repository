# digital-driving-licence: published schemas

Mirrored by `scripts/issuer_schema_sync.py`; do not edit. The publisher stays the
authoritative source. Files are stored byte for byte as published; SHA-256 of
each file as last fetched. The checksum shows that the file is unchanged since it
was fetched; it is not a signature of the publisher.

| File | Source | SHA-256 |
|---|---|---|
| `json-schema-mdl.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl> | `b594117a340b6f382ded57fe9a3823b7e075775a575d2bee33fa4e7999de01f1` |
| `json-schema-mdl5.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl5> | `c8cd7afbb7429f48c19d7434b14b63cc9de6230dd2a001bf65287308657796f8` |
| `vct-mdl1.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl1> | `6b08ed4d79a7a4fe082463882734f5ac534fbae702b069f8f773dddba9e21d62` |
| `vct-mdl2.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl2> | `0397b66a35fd01a13154abba475fb03b54197b4fc3458626f565c7fde36daa14` |
| `vct-mdl3.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl3> | `428835bdc5927ff52516cb699208c97f2bb399844a4e7ab50a9de41bacfddcb8` |
| `vct-mdl4.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl4> | `e18aa9e9adca6901e5290593a14672ed29ea7e6218f127deac72cd0f39e71b9b` |
| `vct-mdl5.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl5> | `270f71d22f032d8425cd5dfad7371c5123c3da53238b1f17be5fa5b5f8f69a6d` |
| `vct-mdl6.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl6> | `1f14b001a37ea15c10dad291459efabe5ee86b3761ce9a6d5f3b011de813405c` |
| `vct-mdl8.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl8> | `5539e72eb52ce4d73b5a7bbb4a9868dea35e79a6796383e3da5fc108a4d1dd4b` |

## Issuer configurations

From the Credential Issuer Metadata (`_data/swiyu-issuer-metadata.csv`).

| Type (`vct`) | Metadata signature | Type Metadata | Schema |
|---|---|---|---|
| `urn:vct:ch.admin.astra.vz.mdl` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl1> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl> |
| `urn:vct:ch.admin.astra.vz.mdl` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl2> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl> |
| `urn:vct:ch.admin.astra.vz.mdl` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl3> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl> |
| `urn:vct:ch.admin.astra.vz.mdl` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl4> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl> |
| `urn:vct:ch.admin.astra.vz.mdl` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl5> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl5> |
| `urn:vct:ch.admin.astra.vz.mdl` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl6> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl5> |
| `urn:vct:ch.admin.astra.vz.mdl` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl8> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl5> |

## Attributes of `json-schema-mdl.json`

Required: listed in `required` of the enclosing object.

| Path | Type | Required |
|---|---|---|
| `vct` | string | yes |
| `iss` | string | yes |
| `nbf` | number | no |
| `exp` | number | no |
| `cnf` | object | no |
| `status` | object | no |
| `sub` | string | no |
| `iat` | number | no |
| `photoImage` | string | yes |
| `lastName` | string | yes |
| `firstName` | string | yes |
| `dateOfBirth` | string | yes |
| `hometown` | string | yes |
| `issuerEntity` | string | yes |
| `issuerEntityDate` | string | yes |
| `dateOfExpiration` | string | yes |
| `licenceCategories` | array | yes |
| `licenceCategories[].categoryCode` | string | yes |
| `licenceCategories[].categoryIcon` | string | yes |
| `licenceCategories[].categoryRestrictions` | string | yes |
| `licenceCategories[].categoryDateOfExpiration` | string | yes |
| `restrictionsA` | string | yes |
| `restrictionsB` | string | yes |
| `dlNumber` | string | yes |
| `signatureImage` | string | yes |
| `policeQRImage` | string | no |

## Attributes of `json-schema-mdl5.json`

Required: listed in `required` of the enclosing object.

| Path | Type | Required |
|---|---|---|
| `vct` | string | yes |
| `iss` | string | yes |
| `nbf` | number | no |
| `exp` | number | no |
| `cnf` | object | no |
| `status` | object | no |
| `sub` | string | no |
| `iat` | number | no |
| `photoImage` | string | yes |
| `lastName` | string | yes |
| `firstName` | string | yes |
| `dateOfBirth` | string | yes |
| `hometown` | string | yes |
| `issuerEntity` | string | yes |
| `issuerEntityDate` | string | yes |
| `dateOfExpiration` | string | yes |
| `licenceCategories` | array | yes |
| `licenceCategories[].categoryCode` | string | yes |
| `licenceCategories[].categoryIcon` | string | yes |
| `licenceCategories[].categoryRestrictions` | string | yes |
| `licenceCategories[].categoryIssueDate` | string | yes |
| `licenceCategories[].categoryDateOfExpiration` | string | yes |
| `restrictionsA` | string | yes |
| `restrictionsB` | string | yes |
| `dlNumber` | string | yes |
| `faberPin` | number | yes |
| `signatureImage` | string | yes |
| `policeQRImage` | string | no |
