# learner-permit-elfa: published schemas

Mirrored by `scripts/issuer_schema_sync.py`; do not edit. The publisher stays the
authoritative source. Files are stored byte for byte as published; SHA-256 of
each file as last fetched. The checksum shows that the file is unchanged since it
was fetched; it is not a signature of the publisher.

| File | Source | SHA-256 |
|---|---|---|
| `json-schema-elfa.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa> | `a76ceb1130288160f34929fc61c49ccdf09013a995805c6f5e8b06736ced6143` |
| `vct-elfa1.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa1> | `58a537f8f67d6e6c7757c013f3fb50f5c60ff9e6dcc4796bddb16fe9005bd5eb` |
| `vct-elfa2.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa2> | `a104056188b0f94d383ec8268a209d09ad4c364023df9ec86b88e32b0b422240` |
| `vct-elfa3.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa3> | `9d1d4ae2489cc85277487dc0a181bc7c8180a718bbb10fbbb7ecb8fac1070553` |
| `vct-elfa4.json` | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa4> | `e490996507327fc242364f0fc1d169f0c07bdca70aa37642ec935e13af648bcc` |

## Issuer configurations

From the Credential Issuer Metadata (`_data/swiyu-issuer-metadata.csv`).

| Type (`vct`) | Metadata signature | Type Metadata | Schema |
|---|---|---|---|
| `urn:vct:ch.admin.astra.vz.elfa` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa1> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa> |
| `urn:vct:ch.admin.astra.vz.elfa` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa2> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa> |
| `urn:vct:ch.admin.astra.vz.elfa` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa3> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa> |
| `urn:vct:ch.admin.astra.vz.elfa` | verified | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa4> | <https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa> |

## Attributes of `json-schema-elfa.json`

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
| `categoryIcon` | string | yes |
| `categoryCode` | string | yes |
| `categoryRestrictions` | string | yes |
| `restrictionsA` | string | yes |
| `restrictionsB` | string | yes |
| `faberPin` | number | yes |
| `licenceNumber` | string | yes |
| `signatureImage` | string | yes |
| `policeQRImage` | string | no |
