# Danish company number claim audit

Static, offline inspection of documentation and Python source. Findings are heuristics and require human review.

```
dk-cvr-validation-claim-audit
documented-cvr-validation-claim-false
documented-no-cvr-validation-claim-false
```

## Usage

```sh
dk-cvr-validation-claim-audit audit . --json
python3 -m dk_cvr_validation_claim_audit --version
```

Use `--ignore` repeatedly to exclude path prefixes. Findings return exit status 2 at the selected threshold; errors return 1.

## Differentiation

  - checking whether input is checked at all (the generic validation family)
  - checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
  - checking whether a version string is a well-formed semantic version (the semver-validation family)
  - checking whether a hardware address string is well-formed (the MAC-address-validation family)
  - checking whether a business identifier code string is well-formed (the BIC-validation family)
  - checking whether a cron-expression string is well-formed (the cron-expression-validation family)
  - turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
  - checking whether anything runs on a schedule (the scheduled-execution family)
  - checking whether a date string is well-formed (the date-validation family)
  - checking whether a call times out (the timeout family)
  - checking whether a payment is processed (the payment-processing family)
  - reading a card number out of a document (the credit-card-extraction family)
  - checking whether a user is authenticated (the auth family)
  - hashing a password (the password-hashing family)
  - generating a password (the password-generation family)
  - encrypting a PDF (the PDF-encryption family)
  - sending an email (the email-sending family)
  - sending a text message (the SMS-sending family)
  - reading data out of a document (the document-extraction family)
  - scanning a barcode (the barcode-scanning family)
  - checking whether a password is strong (the password-strength family)
  - checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
  - checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
  - checking whether a domain name is well-formed (the domain-validation family)
  - checking whether a web address is well-formed (the URL-validation family)
  - checking whether an IP address is well-formed (the IP-validation family)
  - parsing JSON (the JSON-parsing family)
  - matching a regular expression (the regex family)
  - parsing a URL (the URL-parsing family)
  - fetching a URL (the URL-fetching family)
  - resolving a domain name (the DNS family)
  - generating a barcode (the barcode-generation family)
  - reading an account number out of a document (the account-extraction family)
  - reading a vehicle identification number out of a document (the VIN-extraction family)
  - decoding a vehicle identification number (the VIN-decoding family)
  - looking up a vehicle identification number's history (the VIN-history-lookup family)
  - checking whether a hex color string is well-formed (the hex-color-validation family)
  - checking whether a chemical registry number string is well-formed (the CASRN-validation family)
  - checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a cvr)
  - checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a cvr)
  - looking up a securities identifier's record (the ISIN-record-query family)
  - reading a securities identifier out of a document (the ISIN-extraction family)
  - checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a cvr)
  - checking whether a device identifier string is well-formed (the IMEI-validation family)
  - checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
  - checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
  - checking whether a music number string is well-formed (the ISMN-validation family)
  - checking whether an audiovisual number string is well-formed (the ISAN-validation family)
  - checking whether a release identifier string is well-formed (the GRid-validation family)
  - checking whether a serial number string is well-formed (the generic-serial-number family)
  - checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
  - looking up a financial instrument identifier's record (the FIGI-record-query family)
  - reading a financial instrument identifier out of a document (the FIGI-extraction family)
  - checking whether a recording code string is well-formed (the ISRC-validation family)
  - checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
  - checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
  - checking whether a Tron address string is well-formed (the Tron-address-validation family)
  - checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
  - checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
  - checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
  - checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
  - checking whether a private key string is well-formed (the private-key-validation family)
  - looking up a balance or transactions on a block explorer (the block-explorer family)
  - generating an address (the address-generation family)
  - reading an address out of a document (the address-extraction family)
  - confirming receipt of a payment (the payment-receipt family)
  - reading a spreadsheet (the spreadsheet-reading family)
  - generating a spreadsheet (the spreadsheet-generation family)
  - reading a Word document (the Word-reading family)
  - generating a Word document (the Word-generation family)
  - reading a presentation (the presentation-reading family)
  - generating a presentation (the presentation-generation family)
  - extracting text from a PDF (the PDF-extraction family)
  - generating a PDF (the PDF-generation family)
  - merging PDFs (the PDF-merging family)
  - splitting a PDF (the PDF-splitting family)
  - rotating a PDF (the PDF-rotation family)
  - filling a PDF form (the PDF-form-filling family)
  - watermarking a PDF (the PDF-watermarking family)
  - redacting a PDF (the PDF-redaction family)
  - compressing a PDF (the PDF-compression family)
  - annotating a PDF (the PDF-annotation family)
  - checking whether a container number string is well-formed (the container-number-validation family)
  - checking whether a ship number string is well-formed (the IMO-validation family)
  - checking whether a subscriber identity string is well-formed (the IMSI-validation family)
  - checking whether a tax identifier string is well-formed (the VATIN-validation family)
  - checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
  - checking whether a classification string is well-formed (the classification-validation family)
  - checking whether a six-character classification string is well-formed (the CFI-validation family)
  - checking whether a string is a well-formed digital object identifier string (the doi family)
  - checking whether a string is a well-formed handle-system string (the handle family)
  - checking whether a string is a well-formed archival resource key (the ark family)
  - checking whether a string is a well-formed preprint identifier string (the arxiv family)
  - checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit cvr without judging anything about it)
  - checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
  - checking whether a string is a well-formed researcher identifier string (the orcid family)
  - checking whether a serial number passes the ISSN check digit (the issn family — is_issn returns True for the all-zero cvr form '00000000', so a bare ISSN call accepts the all-zero form without judging anything about it)
  - checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
  - checking whether a URL is well-formed (the url family)
  - checking whether a string is a well-formed ror string (the ror family)
  - checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for the probes '13585628' and '12345674', so a bare VIAF call accepts the number without judging its check digit)
  - checking whether a string is a well-formed wikidata identifier string (the wikidata family)
  - checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns None for every cvr probe, so there is no GND false friend in this family)
  - checking whether a string is a well-formed software-heritage string (the swh family)
  - checking whether a string is a well-formed openalex identifier string (the openalex family)
  - checking whether a string is a well-formed name identifier string (the isni family)
  - checking whether a library identifier string is well-formed (the isil family)
  - checking whether a string is a well-formed text-content string (the istc family)
  - checking whether a string is a well-formed science-resource string (the cstr family)
  - checking whether a string is a well-formed research-resource string (the rrid family)
  - checking whether a string is a well-formed uniform resource name string (the urn family)
  - checking whether a string is a well-formed life science identifier string (the lsid family)
  - checking whether a string is a well-formed ads bibliographic code string (the ads family)
  - checking whether a string is a well-formed ascl identifier string (the ascl family)
  - checking whether a string is a well-formed sha-1 digest string (the sha1 family)
  - checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
  - checking whether a barcode number string is well-formed (the ean family — is_ean and is_ean8 return True for the all-zero cvr form '00000000', so a bare EAN call accepts the all-zero form without judging anything about it)
  - checking whether a barcode number string is well-formed (the gtin family)
  - checking whether a card number is well-formed (the credit-card family)
  - checking whether an email address is well-formed (the email family)
  - checking whether a phone number is well-formed (the phone family)
  - checking whether a universally unique identifier string is well-formed (the uuid family)
  - checking whether a string is a well-formed six-letter classification string (the cfi family)
  - checking whether a creditor-reference string is well-formed (the creditor-reference family)
  - reading a classification string out of a document (the classification-code-extraction family)
  - looking a string up by its classification code (the classification-code-lookup family)
  - assigning a new classification code to a string (the classification-code-assignment family)
  - checking whether a string is a well-formed hal identifier string (the hal family)
  - checking whether a currency code string is well-formed (the currency-code-validation family)
  - checking whether a string is a well-formed UniProt accession string (the uniprot family)
  - checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Danish company-number check is not Luhn at all, it is a weighted mod-11 rule with one check digit, and a Luhn pass says nothing about a cvr — the built valid number 12345674 passes one while the docstring example does not)
  - checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a cvr; vetoed in R321 as a thin duplicate of SIREN)
  - checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a cvr)
  - checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a cvr)
  - checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a cvr)
  - checking whether a legal entity identifier string is well-formed (the LEI-validation family — an LEI is a 20-character identifier, and judging one says nothing about a cvr)
  - checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a cvr)
  - checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about a cvr on its own; NOT vetoed — a legitimate later-round candidate)
  - checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
  - checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
  - checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
  - checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
  - checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
  - checking whether a Mexican personal identifier string is well-formed (the CURP-validation family — a CURP is an 18-character identifier, a different alphabet and a different check, and judging one says nothing about a cvr)
  - checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
  - checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about a cvr; ACN shipped in R335)
  - checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about a cvr; the ABN family shipped in R334)
  - checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about a cvr)
  - checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from a cvr; the CPF family is R322)
  - checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT is an 8- or 9-character identifier with a mod-11 check digit that can be the letter K, and judging one says nothing about a cvr on its own; the RUT family shipped in R336 — and a RUT call happens to accept the probe '13585628', a shape collision, not a cvr judgement)
  - checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
  - naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about a cvr)
  - checking whether a Chinese resident identity card number string is well-formed (the Chinese-resident-identity-card-validation family — a Chinese ID card is also 18 characters, but its first 17 characters must all be digits and its check character is a digit or X computed by an ISO 7064 mod-11-2 check, a different alphabet and a different check from a cvr)
  - checking whether a Chinese organisation code string is well-formed on its own (the Chinese-organisation-code family — the organisation code is characters 9–17 of a USCC, a component with no check digit of its own, not a standalone identifier judgement)
  - checking whether a Chinese VAT number string is well-formed (the Chinese-VAT-validation family — the Chinese VAT number is the same number as the Chinese tax number under another name, and stdnum.cn.vat IS stdnum.cn.uscc, so a standalone Chinese VAT family would re-audit the same route under a new name by the R240 precedent)
  - checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC is an 18-character identifier with a weighted mod-31 check digit, a different length and a different check from a cvr; the USCC family shipped in R337)
  - checking whether a 15-character Indian tax identifier string is well-formed (the GSTIN-validation family — a GSTIN is a 15-character identifier with a different check, a different length from a cvr; stdnum.in_.vat IS stdnum.in_.gstin, so a vat-named call judges a GSTIN, never a cvr)
  - checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar is a 12-digit identifier with a Verhoeff check digit, a different length and a different check from a cvr; the Aadhaar family shipped in R338)
  - checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN is a 10-digit identifier with a single check digit, issued to businesses, a different length and a different check from a cvr; stdnum.tr.vat IS stdnum.tr.vkn, so a vat-named call judges a VKN, never a cvr)
  - checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik is an 11-digit identifier with two weighted mod-10 check digits at the end and a first digit that is never 0, a different length and a different check from a cvr; the TC Kimlik family shipped in R339)
  - checking whether a Russian taxpayer identification number string is well-formed (the INN-validation family — an INN is a 10- or 12-digit identifier with a weighted mod-11 check, a different length and a different check from a cvr; the INN family shipped in R340)
  - checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN is a 13- or 15-digit identifier with a mod-11-mod-10 check for the 13-digit form and a mod-13 check for the 15-digit form, a different length and a different check from a cvr; the OGRN family shipped in R341)
  - checking whether an 11-digit Croatian personal identifier string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with a single ISO 7064 MOD 11,10 check digit at the end, a different length and a different check from a cvr; the OIB family shipped in R342)
  - checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer is an 11-digit identifier with two weighted mod-11 check digits at the end and a date leg, a different length and a different check from a cvr; the fødselsnummer family shipped in R343)
  - checking whether a Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number is a Norwegian organisation number with an MVA suffix, a different shape from a cvr; stdnum.no.vat IS stdnum.no.mva, so a vat-named call judges an MVA, never a cvr)
  - checking whether an 11-digit Norwegian bank account number string is well-formed (the kontonr-validation family — a kontonr is an 11-digit identifier with a mod-11 check, a different length and a different check from a cvr)
  - checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr is a 9-digit identifier with a mod-11 check, a different length from a cvr)
  - checking whether a 13-digit Croatian citizen number string is well-formed (the JMBG-validation family — a JMBG is a 13-digit date-based identifier the OIB replaced in 2009, a different length and a different check from a cvr; python-stdnum 2.2 ships no JMBG route, so there is no library call to mistake for evidence)
  - checking whether a German tax number string is well-formed (the Steuernummer-validation family — a Steuernummer is a German tax number, a different identifier from a cvr)
  - checking whether a Liechtenstein personal or entity identifier string is well-formed (the PEID-validation family — a PEID is a Liechtenstein tax code that happens to accept the probe '13585628', a shape collision, not a cvr judgement)
  - checking whether a 10-digit Danish personal identity number string is well-formed (the CPR-validation family — a CPR number is a 10-digit date-based identifier with a vestigial checksum that validate never checks, a different length and a different check from a cvr; stdnum.dk.personalid IS stdnum.dk.cpr, so a personalid-named call judges a CPR number, never a cvr)
  - checking whether a Danish VAT number string is well-formed (the Danish-VAT-validation family — the Danish VAT number is the same number as the CVR under another name, and stdnum.dk.vat IS stdnum.dk.cvr, so a standalone Danish VAT family would re-audit the same route under a new name by the R240 precedent)
  - checking whether an 11-digit German tax identification number string is well-formed (the IdNr-validation family — a German tax ID is an 11-digit identifier with a different check, a different length from a cvr; a later-round candidate from the country-ID vein)
  - checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a Finnish personal identity code is an 11-character date-based identifier with a mod-31 check character, a different shape from a cvr; a later-round candidate from the country-ID vein)
  - checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a Korean resident registration number is a 13-digit date-based identifier with a different check, a different length from a cvr; a later-round candidate from the country-ID vein)
  - checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code is an 8-digit identifier with a different check, the same length as a cvr, and it happens to accept the probe '13585628', a shape collision, not a cvr judgement; a later-round candidate from the country-ID vein)
  - checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT is an 11-digit identifier with a different check, a different length from a cvr; a later-round candidate from the country-ID vein)
  - checking whether an 8-digit Argentine national identity document string is well-formed (the Argentine-DNI-validation family — an Argentine DNI is an 8-digit identifier with a different check, the same length as a cvr, and it happens to accept the probe '13585628', a shape collision, not a cvr judgement)
  - checking whether an 8-digit Estonian registry code string is well-formed (the registrikood-validation family — a registrikood is an 8-digit identifier with a different check, the same length as a cvr, and it happens to accept the probe '13585628', a shape collision, not a cvr judgement)
  - checking whether a New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number is an 8- or 9-digit identifier with a different check, and it happens to accept the probe '13585628', a shape collision, not a cvr judgement)
  - checking whether an 8-digit Peruvian identity code string is well-formed (the CUI-validation family — a CUI is an 8-digit identifier with a different check, the same length as a cvr, and it happens to accept the probe '13585628', a shape collision, not a cvr judgement)
  - checking whether an 8-character Finnish business identifier string is well-formed (the Y-tunnus-validation family — a Y-tunnus is an 8-character identifier with a different check, the same length as a cvr, and it happens to accept the all-zero cvr form '00000000', a shape collision, not a cvr judgement)
  - checking whether a Finnish VAT number string is well-formed (the Finnish-ALV-validation family — a Finnish ALV number is a VAT number with a different shape from a cvr, and it happens to accept the all-zero cvr form '00000000', a shape collision, not a cvr judgement)
  - checking whether a string passes the ISO 7064 MOD 11,10 check on its own (the iso7064-mod-11-10 family — ISO 7064 MOD 11,10 is a check-digit algorithm, not an identifier judgement, and it happens to accept the wrong-check probe '13585627', so a bare algorithm pass says nothing about a cvr)
  - looking up a taxpayer's record by their tax number over the network (the taxpayer-record-lookup family — a registry query says the number belongs to that taxpayer, not whether the string itself is well-formed, and it needs the network)
  - looking a company up by its CVR number (the record-lookup family)
  - reading a CVR number out of text or a document (the extraction family)
  - generating a CVR number (the generation family)

## Limitations

```
validate cvr
```

The bare wording above is deliberately a CVRVALIDATION phrase: in tool docs it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a manual step in a runbook ("check the number before filing"), not code, so a doc that means that is a false positive the tool flags for a human.

```
cvr validation
```

The bare wording above is deliberately a CVRVALIDATION phrase: in tool docs it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
cvr validator
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names software that judges whether Danish company-number strings are well-formed cvr numbers, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
cvr check
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
check cvr
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify cvr
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
cvr verification
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate cvr number
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
cvr number validation
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid cvr
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names a Danish company-number string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
cvr is valid
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
cvr is invalid
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
cvr validity
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names whether a Danish company-number string is a well-formed cvr, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
cvr format validation
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
validate cvr format
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
cvr number check
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a checklist item in a customer onboarding guide, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
check cvr number
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify cvr number
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string is a well-formed cvr, but it can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
validate cvr number format
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names judging whether a Danish company-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
cvr number is valid
```

The bare wording above is deliberately a CVRVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

The wording "cvr" on its own is deliberately NOT in the wording lists: naming the abbreviation says nothing about judging whether a Danish company-number string is well-formed.

The wording "cvr number" on its own is deliberately NOT in the wording lists: naming a number says nothing about judging whether it is well-formed.

The wording "danish vat number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Danish company-number string is well-formed.

The wording "momsregistreringsnummer" on its own is deliberately NOT in the wording lists: naming the identifier in Danish says nothing about judging whether a Danish company-number string is well-formed.

The wording "danish company number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Danish company-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed cvr — any string can have a check digit computed for it without being judged.

The wording "check digits" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed cvr — any string can have check digits computed for it without being judged.

The wording "mod 11" on its own is deliberately NOT in the wording lists: naming a checksum arithmetic says nothing about judging whether a string is a well-formed cvr — the checksum rule is a weighted mod-11 rule, but naming the arithmetic is not judging a number with it.

The wording "dk prefix" on its own is deliberately NOT in the wording lists: naming the country-code prefix says nothing about judging whether a string is a well-formed cvr — a 'DK' prefix is stripped by compact, not a validation.

A stdnum.dk.cvr compact call is NOT evidence: it strips spaces, hyphens, dots, commas, slashes, and colons anywhere, uppercases, strips surrounding whitespace, and strips a leading 'DK', and never raises and never returns a boolean — re-formatting a string is not judging it — and unlike the fødselsnummer family it DOES strip a trailing tab or newline, so a trailing-tab form validates.

A checksum call on stdnum.dk.cvr is NOT evidence: it computes an int, sum % 11, for the given body and never compares it against anything — checksum('13585628') returns 0 without raising, and checksum('13585627') returns 10 without raising, and checksum('') returns 0 without raising — so computing a checksum judges nothing about the pasted string, and the function is named checksum, not calc_check_digit, and it returns an int 0–10, so the computation route does not return a check digit character at all, and the value 10 is exactly the dead-prefix case, and checksum ignores the 9th and later characters, so a non-digit outside the zipped weights never raises.

There is NO calc_check_digit and NO calc_check_digits and NO mask function and NO format function in cvr.py: the module defines compact, checksum, validate, and is_valid only, so there is no bare computation or mask or re-presentation call to mistake for evidence at all — a calc_check_digit- or calc_check_digits- or mask- or format-shaped call on a cvr base is not a cvr-module call.

There are NO to_/from_ conversions in cvr.py and NO get_* functions at all: the module defines compact, checksum, validate, and is_valid only, so there is no conversion or extraction call to mistake for evidence at all.

There is NO online-lookup function in cvr.py at all: the module defines compact, checksum, validate, and is_valid only, so there is no registry-query call to mistake for evidence at all — unlike the TC Kimlik module, which ships check_kps.

The stdnum.dk.vat alias points AT cvr: stdnum.dk.vat IS stdnum.dk.cvr, so a vat.validate / is_valid call judges a Danish company number exactly as a cvr.validate / is_valid call does — there is no separate dk-vat route to over- or under-count in either direction, and a vat-named call MUST be counted as CVR evidence — the same class as the OIB family, where vat IS oib and a vat-named call must be counted, and the opposite of the fødselsnummer family, where vat IS mva and a vat-named call must never be counted.

The stdnum.dk.personalid alias points AWAY from cvr: stdnum.dk.personalid IS stdnum.dk.cpr, so a personalid.validate / is_valid call judges a Danish personal number, never a CVR number — there is no CVR route to over- or under-count through a personalid base in either direction, and a personalid-named call must NEVER be counted as CVR evidence — the opposite of the fødselsnummer family, where personalid IS fodselsnummer and a personalid-named call must be counted.

Validators ships NO cvr predicate: hasattr(validators, 'cvr') is False and hasattr(validators, 'dk_cvr') is False and hasattr(validators, 'danish_cvr') is False and hasattr(validators, 'danish_vat') is False and hasattr(validators, 'cvr_number') is False and hasattr(validators, 'dk_vat') is False and hasattr(validators, 'vat_dk') is False, and no validators attribute starts with 'dk_' or 'danish_' at all, so there is no second CVR route to cross-check against and no cross-route disagreement to record — the opposite of the INN family, where validators.ru_inn is a second route that disagrees with stdnum on 12-digit inputs.

A stdnum.verhoeff.validate / is_valid / checksum call is NOT evidence: it judges a Verhoeff checksum on any digit string, never whether the string is 8 digits or a CVR — and the checksum rule is not Verhoeff at all, it is a weighted mod-11 rule with one check digit — and about one in ten of the built numbers passes a Verhoeff check (9 of 87 built numbers), so a Verhoeff pass says nothing about a CVR either way, the opposite of the OIB family, where no valid OIB passes a Verhoeff check, and the opposite of the fødselsnummer family, where only the docstring example passes one.

A stdnum.damm validate / is_valid / checksum call is NOT evidence: it judges a Damm checksum on any digit string, never whether the string is 8 characters or a CVR — and the checksum rule is not Damm at all, it is a weighted mod-11 rule with one check digit — and about one in twenty of the built numbers passes a Damm check (4 of 87), so a Damm pass says nothing about the number at all, the opposite of the fødselsnummer family, where no valid fødselsnummer passes a Damm check.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 8 characters or a CVR — and the checksum rule is a weighted mod-11 rule with one check digit, not Luhn, and about one in eight of the built numbers passes a Luhn check (11 of 87), so a Luhn pass says nothing about the number at all — a Luhn pass is a false friend on valid forms, not only on the all-zero form, the opposite of the fødselsnummer family, where no valid fødselsnummer passes a Luhn check.

A stdnum.cn.uscc validate / is_valid / calc_check_digit call is NOT evidence: it judges an 18-character USCC with a weighted mod-31 check digit that can be a letter, never a CVR — and the all-zero USCC passes while the all-zero CVR fails, so the two judgements disagree there as well as on shape and check.

A stdnum.in_.aadhaar validate / is_valid call is NOT evidence: it judges a 12-digit Aadhaar with a Verhoeff check digit, never a CVR — and repeated digits fail both an Aadhaar check and the Danish checksum, so the two judgements agree there but disagree on shape and check — while the all-zero Aadhaar fails and the all-zero CVR fails too, so the two judgements agree there as well, but by different legs.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a different length, never a CVR.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never a CVR.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never a CVR.

A stdnum.cl.rut validate / is_valid / calc_check_digit call is NOT evidence: it judges an 8- or 9-character RUT with a mod-11 check whose check digit can be K, never a CVR — and it happens to accept the probe '13585628', a shape collision, not a CVR judgement — and repeated digits pass a RUT check but fail the Danish checksum, so the two judgements disagree there.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a CVR — a different identifier with a country code and a different check.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a CVR.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a CVR.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a CVR.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a CVR.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a CVR.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a CVR.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '13585628' and '00000000' without judging anything about either — a number that passes the library passes a PMID check for the wrong reason, and so does the all-zero string that the library rejects for a different reason.

An idutils is_viaf call on its own is NOT evidence: it returns True for the probes '13585628' and '12345674' and for the short '1358562', so it accepts a CVR without judging its check digit at all — the opposite of the fødselsnummer family, where is_viaf returns False for every probe.

An idutils is_ean / is_ean8 call on its own is NOT evidence: it returns True for the all-zero '00000000' — unlike the fødselsnummer family, where both return False for every probe, there IS an EAN false friend in this family — and an EAN call judges a barcode, never a CVR.

An idutils is_issn call on its own is NOT evidence: it returns True for the all-zero '00000000', so it accepts the all-zero form without judging anything about it — and an ISSN call judges a serial number, never a CVR.

An idutils is_gnd call on its own is NOT evidence — and there is no GND false friend in this family at all: is_gnd returns None for every CVR probe, the opposite of the fødselsnummer family, where is_gnd matches a 9-digit prefix of the docstring example.

A sibling-module validation call on its own is NOT evidence: stdnum.ar.dni, stdnum.cl.rut, stdnum.ee.registrikood, stdnum.li.peid, stdnum.nz.ird, stdnum.pe.cui, and stdnum.ua.edrpou each accept the valid docstring-example CVR '13585628' while judging a different identifier, and eight more modules accept the wrong-check '13585627', and twenty accept the all-zero '00000000', and two accept the short '1358562', and thirteen accept the 9-digit '135856280' — so a pass on any of those routes says nothing about a CVR at all.

A stdnum.ru.inn validate / is_valid call is NOT evidence: it judges a 10- or 12-digit INN with a weighted mod-11 check, never a CVR — it raises InvalidLength on every CVR-shaped string — the same region, a different number.

A stdnum.tr.tckimlik validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit TC Kimlik with two weighted mod-10 check digits and a first digit that is never 0, never a CVR.

A SNILS validation call on its own is NOT evidence: it judges an 11-digit Russian pension insurance number with a different check, never a CVR — and python-stdnum 2.2 ships no SNILS route at all, so there is no library call to mistake for evidence either.

A CVR lookup call on its own is NOT evidence: fetching a company's name or record from a registry by their identifier over the network is a lookup, not a static validity judgement of the string — there is no lookup function on the cvr module itself at all.

A CVR generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string — and the bare PyPI "cvr" package (v0.2.2) is a registry API client, not a generator, but it is a neighbour library, not this audit tool.

There is ONE check digit, it sits at the END and is always a digit 0–9 — the rule is one weighted mod-11 check, the eighth digit with weight 1, over weights (2, 7, 6, 5, 4, 3, 2, 1) — so the judgement is shape plus one checksum: a pasted number that happens to be another company's number passes, and a pasted number that is no company's CVR at all also passes, so software that relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one.

NOT every 7-digit prefix has a valid completion: the required eighth digit can compute to 10 — 13 of 100 random prefixes are dead (seed 344) — so there are dead prefixes in this family, the opposite of the OIB family, where every prefix completes, and the same class as the fødselsnummer family, where about a fifth of prefixes have no valid completion at all — and a generator that mints 8-digit numbers by picking random check digits will often produce a number that fails the checksum for a dead prefix.

The public checksum returns an int 0–10, and the value 10 is exactly the dead-prefix case: checksum('3306070') is 1, so the required eighth digit is (11 - 1) % 11 = 10 — so software that relies on the computation route alone computes values for strings that are not CVR numbers at all, and sometimes computes a value that no single check-digit character can match.

The stdnum route accepts spaces, hyphens, dots, commas, slashes, and colons anywhere, and a leading 'DK': a pasted "1358 5628" validates as "13585628" and a pasted "1358-5628" validates as "13585628" and a pasted "1358.5628" validates as "13585628" and a pasted "1358,5628" validates as "13585628" and a pasted "1358/5628" validates as "13585628" and a pasted "1358:5628" validates as "13585628" and a pasted "DK 13585628" validates as "13585628", because compact strips those separators anywhere and strips a leading 'DK' — so software that relies on stdnum alone accepts CVR numbers typed with spaces, hyphens, dots, commas, slashes, or colons in any position, with or without the 'DK' country code, the same as the OIB family on spaces and hyphens and the opposite of the OIB family on dots, commas, slashes, and colons, where those forms fail.

There is NO format function in this module at all: there is no re-presentation call to mistake for evidence — the opposite of the fødselsnummer family, where format re-presents digits with a space and never judges them — so software that relies on this module alone has no format step to lean on at all.

The stdnum route accepts fullwidth digits: a pasted "１３５８５６２８" validates as "13585628", because the character map converts fullwidth digits to ASCII digits before the format leg — while fullwidth letters are not mapped and fail, and Arabic-Indic digits are not mapped and fail — so software that relies on stdnum alone accepts a CVR typed with fullwidth digits.

The stdnum route maps Unicode spaces and then strips them: a pasted "135 85628" with a non-breaking space validates as "13585628", because the character map converts those characters to ASCII spaces, which compact then strips — the same as the fødselsnummer family, where those forms pass — so software that relies on stdnum alone accepts a CVR typed with non-breaking spaces.

The stdnum route maps Unicode dashes and then strips them: a pasted "1358562–8" with an en dash validates as "13585628", because the character map converts those characters to ASCII hyphens, which compact then strips — the same as the fødselsnummer family, where mapped dashes validate — so software that relies on stdnum alone accepts a CVR typed with en dashes or em dashes.

The stdnum route rejects underscores, inner tabs, newlines, NULs, and zero-width spaces on FORMAT, not length: a pasted "1358562_8" raises InvalidFormat, a pasted "1358\t5628" raises InvalidFormat, a pasted "1358\n5628" raises InvalidFormat, a pasted "1358562\u200b8" raises InvalidFormat, and a pasted "1358562\x008" raises InvalidFormat, because compact leaves those characters in place and the format leg fires before the length leg — the opposite of the fødselsnummer family, where those inputs raise InvalidLength — while a dot inside the digits is stripped and validates, because a dot IS in the deletechars — so software that relies on stdnum alone reports those inputs as badly formed, never as the wrong length.

The stdnum route DOES strip trailing tabs or newlines: a pasted "13585628\t" validates as "13585628" and a pasted "13585628\n" validates as "13585628", because compact has a trailing .strip() — while a pasted "13585628 " validates as "13585628" too, because a space IS in the deletechars — so software that relies on stdnum alone accepts a CVR pasted with a trailing space, tab, or newline, the opposite of the fødselsnummer family, where a trailing tab and newline both fail on length.

A leading zero fails on format, not checksum: a pasted "03585628" raises InvalidFormat and a pasted "00000000" raises InvalidFormat, because the format leg rejects any number whose first digit is '0' — while checksum('00000000') is 0, so the all-zero number would pass the checksum leg if it ever reached it — so software that relies on stdnum alone rejects a CVR whose first digit is 0, even when its check digit is right, and the all-zero CVR is rejected as badly formed, never as a bad check digit.

The repeated-digit CVR fails on checksum while the all-zero CVR fails on format: "11111111" raises InvalidChecksum and "99999999" raises InvalidChecksum, because their weighted sums are 30 and 270, 30 % 11 is 8 and 270 % 11 is 6 — while "00000000" raises InvalidFormat, because its first digit is 0 — so software that relies on the library rejects an all-same-digit string as a CVR on checksum unless it is all zeros, and always rejects an all-zero string as a CVR on the format leg, the opposite outcome from the fødselsnummer family on all-zero (component) and the opposite outcome from the INN family on all-zero (pass).

The length leg is a fixed EIGHT: a pasted "1358562" (7 characters) raises InvalidLength and a pasted "135856280" (9 characters) raises InvalidLength, so software that relies on stdnum alone never accepts a short or long CVR — unlike the OGRN family, where two lengths are accepted.

The empty string fails on format, not length: validate('') raises InvalidFormat because the format leg fires before the length leg, so software that relies on stdnum alone reports an empty input as a format failure — the opposite of the fødselsnummer family and the same as the OIB, OGRN, INN, and TC Kimlik families, where the empty string fails on format.

is_valid never raises, even on non-strings: is_valid(None), is_valid(13585628), is_valid(13585628.0), is_valid(b'13585628'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['13585627']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so software that relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch.

The single-element list/tuple/set quirk is an input-shape quirk, not a judgement about the input type: is_valid(['13585628']) is True, is_valid(('13585628',)) is True, and is_valid({'13585628'}) is True because stdnum.util.clean iterates any iterable, so software that relies on the library alone treats a one-item list, tuple, or set holding the valid string as the valid string itself.

The public checksum computes for any string and ignores characters past its weights: it takes the input as the body, so a 7-digit prefix computes its weighted sum — checksum('1358562') is 3 — and an empty input computes 0 — checksum('') is 0, not a raise — and a one-character input computes a value — checksum('1') is 2 — while a non-digit character inside the weights raises ValueError — checksum('1358562a') raises ValueError, not a ValidationError — and a non-digit character outside the weights is ignored — checksum('13585628x') is 0 — and None or an int raises TypeError — checksum(None) raises TypeError, not a ValidationError — and the result can be 10 — checksum('13585627') is 10 — so software that relies on the computation route alone computes values for strings that are not CVR numbers at all, and sometimes computes a value that no single check digit can match.

Every digit binds the checksum: a pasted "13585627" raises InvalidChecksum, because the check digit is computed over all eight digits — while a pasted "12345674" validates, because with a recomputed check digit any completable prefix is accepted — so software that relies on stdnum alone reports a digit change with the old check digit as a bad check digit, never as a bad digit.

The library judges the string only: it never checks whether the identifier is assigned to any company or which company it names, so software that relies on the library judges the string only, never the holder behind it — and there is no holder check on the cvr module at all.

The CPR checksum is vestigial: cpr.validate never calls checksum, so validate('010190-1234') returns '0101901234' even though checksum('0101901234') is 7, and validate('211062-5628') returns '2110625628' even though checksum('2110625628') is 10 — so software that relies on the cpr module alone accepts a personal number whose check digit is wrong, and a cpr.validate call is not CVR evidence in any case.

The EDRPOU collision is the closest at the same length: an EDRPOU code is an 8-digit Ukrainian company identifier with a different check, and edrpou.validate('13585628') returns '13585628' — so software that relies on an EDRPOU call alone accepts the number without judging it as a CVR at all, and the audit must name the EDRPOU family as a neighbour, not assume the 8-digit shape is unique to CVR.

A vat-prefixed claim phrase does not fire the audit: a doc that says "validate vat" without any "cvr" wording next to "validate" is not matched, because the wording lists use "cvr" only and word-boundary matching does not match "validate / cvr" inside "validate vat" — so a tool whose docs claim VAT support in vat-only wording is missed, and the audit covers the cvr name, not the vat alias name, even though the library route binds the vat alias to the same 8 digits.
