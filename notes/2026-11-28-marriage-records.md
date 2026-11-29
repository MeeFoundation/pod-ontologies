# Marriage records

A new form type records a marriage: `marriages:MarriageRecord`, in a new peer ontology, `other/marriages.ttl`, with its shapes in `other/shacl/marriages-shacl.ttl`.

## One record for the license and the certificate

In the United States a marriage license is issued under one state's law, usually by a county clerk. Once the marriage is solemnized and the signed license returned, the registrar records it, and that same document, or a certified copy of it, is the marriage certificate. Many states print both on one form. So there is one class, not a license class and a certificate class kept in step. It carries:

- **License fields:** issuing state (required, a two-letter USPS code), issuing county, license number, issue date and expiration date.
- **Ceremony fields:** marriage date (required), location, officiant and witnesses.
- **Recording fields:** recorded date and certificate number.

The state, not the county, is the jurisdiction the record belongs to, because marriage licensing is state law.

## Where it goes

Under rule 1 of "Where a New Term Goes", a record goes in its own `other/` file. It is not an `idoc:IdentityDocument`, because a marriage record does not identify a person. `persona.ttl` gains only the thin link `p:hasMarriage`. Either spouse may assert that link to the same record.

## Party nodes

Each spouse is a `marriages:MarriageParty` node: one spouse *as the document records them*. It names the actual `p:Person` through `marriages:spouse` (exactly one), so the marriage can be found from either spouse. It also carries what the license asked of that applicant:

- names before and after the marriage
- birth date and place
- residence
- parents (at most two)
- number of previous marriages

These are claims of the document, so they sit on the party node rather than on the person, the way an `idoc:Passport` carries its own date of birth. Every name on the record is a bare string, not a CCO designator, the same reasoning as `dp:spousePartnerName`. The shape requires exactly two parties.

CCO's Married stasis (`cco:ont00000895`) and Wedding act (`cco:ont00000725`) are the underlying entities. They are named but not instantiated, the same flat-record choice `ma:MedicalAppointmentRecord` makes.

## Category and template

`podcat:MarriageLicense` sits under `podcat:State`. Its template, `ctpl:MarriageLicenseTemplatePod`, declares a form tool governed by `marriageshapes:MarriageRecordShape`.

## Example

The *Marriage License* pod (pod-58, in Alice's default space) holds two graphs:

- graph 114: the member stub.
- graph 115: Alice and Dave's Texas marriage record, `formTopic: ":Alice_Dave_Marriage"`.
