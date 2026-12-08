# Postal code claim audit

The audit tool inspects documentation and Python syntax without executing source. It reports disagreements for human review. It works offline.

Install from a distribution with `pip install` and run:

```
postal-code-validation-claim-audit audit . --json
postal-code-validation-claim-audit --version
python3 -m postal_code_validation_claim_audit audit .
```

The result identifiers are:

```
documented-postal-code-validation-claim-false
documented-no-postal-code-validation-claim-false
```

The `audit` command accepts a directory, repeatable `--ignore PREFIX`, `--fail-on high|medium`, `--json`, and `--verbose`. It returns 0 for a pass, 2 for findings at the selected threshold, and 1 for usage or I/O errors.

## Differentiation

checking whether input is checked at all (the generic validation family)
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
checking whether a version string is a well-formed semantic version (the semver-validation family)
checking whether a hardware address string is well-formed (the MAC-address-validation family)
checking whether a business identifier code string is well-formed (the BIC-validation family)
checking whether a cron-expression string is well-formed (the cron-expression-validation family)
turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
checking whether anything runs on a schedule (the scheduled-execution family)
checking whether a date string is well-formed (the date-validation family)
checking whether a call times out (the timeout family)
checking whether a payment is processed (the payment-processing family)
reading a card number out of a document (the credit-card-extraction family)
checking whether a user is authenticated (the auth family)
hashing a password (the password-hashing family)
generating a password (the password-generation family)
encrypting a PDF (the PDF-encryption family)
sending an email (the email-sending family)
sending a text message (the SMS-sending family)
reading data out of a document (the document-extraction family)
scanning a barcode (the barcode-scanning family)
checking whether a password is strong (the password-strength family)
checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
checking whether a domain name is well-formed (the domain-validation family)
checking whether a web address is well-formed (the URL-validation family)
checking whether an IP address is well-formed (the IP-validation family)
parsing JSON (the JSON-parsing family)
matching a regular expression (the regex family)
parsing a URL (the URL-parsing family)
fetching a URL (the URL-fetching family)
resolving a domain name (the DNS family)
generating a barcode (the barcode-generation family)
reading an account number out of a document (the account-extraction family)
reading a vehicle identification number out of a document (the VIN-extraction family)
decoding a vehicle identification number (the VIN-decoding family)
looking up a vehicle identification number's history (the VIN-history-lookup family)
checking whether a hex color string is well-formed (the hex-color-validation family)
checking whether a chemical registry number string is well-formed (the CASRN-validation family)
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an iso7064 string)
looking up a securities identifier's record (the ISIN-record-query family)
reading a securities identifier out of a document (the ISIN-extraction family)
checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an iso7064 string)
checking whether a device identifier string is well-formed (the IMEI-validation family)
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
checking whether a music number string is well-formed (the ISMN-validation family)
checking whether an audiovisual number string is well-formed (the ISAN-validation family)
checking whether a release identifier string is well-formed (the GRid-validation family)
checking whether a serial number string is well-formed (the generic-serial-number family)
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
looking up a financial instrument identifier's record (the FIGI-record-query family)
reading a financial instrument identifier out of a document (the FIGI-extraction family)
checking whether a recording code string is well-formed (the ISRC-validation family)
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
checking whether a Tron address string is well-formed (the Tron-address-validation family)
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
checking whether a private key string is well-formed (the private-key-validation family)
looking up a balance or transactions on a block explorer (the block-explorer family)
generating an address (the address-generation family)
reading an address out of a document (the address-extraction family)
confirming receipt of a payment (the payment-receipt family)
reading a spreadsheet (the spreadsheet-reading family)
generating a spreadsheet (the spreadsheet-generation family)
reading a Word document (the Word-reading family)
generating a Word document (the Word-generation family)
reading a presentation (the presentation-reading family)
generating a presentation (the presentation-generation family)
reading a PDF (the PDF-reading family)
generating a PDF (the PDF-generation family)
splitting a PDF (the PDF-splitting family)
rotating a PDF (the PDF-rotation family)
filling a PDF form (the PDF-form-filling family)
watermarking a PDF (the PDF-watermarking family)
redacting a PDF (the PDF-redaction family)
compressing a PDF (the PDF-compression family)
annotating a PDF (the PDF-annotation family)
checking whether a container number string is well-formed (the container-number-validation family)
checking whether a ship number string is well-formed (the IMO-validation family)
checking whether a subscriber identity string is well-formed (the IMSI-validation family)
checking whether a tax identifier string is well-formed (the VATIN-validation family)
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
checking whether a classification string is well-formed (the classification-validation family)
checking whether a six-character classification string is well-formed (the CFI-validation family)
checking whether a string is a well-formed digital object identifier string (the doi family)
checking whether a string is a well-formed handle-system string (the handle family)
checking whether a string is a well-formed archival resource key (the ark family)
checking whether a string is a well-formed preprint identifier string (the arxiv family)
checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit iso7064 string without judging anything about it)
checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
checking whether a string is a well-formed researcher identifier string (the orcid family)
checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with the same ISO 7064 MOD 11,10 check digit and no repeat rule and no first-digit rule, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about an iso7064 string)
checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about an iso7064 string)
checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single dihedral-group check digit, and judging one says nothing about an iso7064 string)
checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN has a different weighted check, and judging one says nothing about an iso7064 string)
checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about an iso7064 string)
checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about an iso7064 string)
checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and it accepts the probe '36574261890' with an incorrect check digit, the all-zero '00000000000', and the short '3657426180', so judging one says nothing about an iso7064 string)
checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about an iso7064 string)
checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about an iso7064 string)
checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and judging one says nothing about an iso7064 string; the R345 family)
checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a HETU has a date leg, a century sign, an individual-number range, and a mod-31 check character, and judging one says nothing about an iso7064 string; the R346 family)
checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — an RRN has a date leg, a place leg, and a single mod-11 weighted check digit, and judging one says nothing about an iso7064 string; the R347 family)
checking whether an 8-digit Ukrainian company code string is well-formed (the EDRPOU-validation family — an EDRPOU code has a mod-11 weighted check digit under a different weight rule, and judging one says nothing about an iso7064 string; the R348 family)
checking whether an 11-digit Argentine tax code string is well-formed (the CUIT-validation family — a CUIT has a mod-11 check digit under weights five, four, three, two, seven, six, five, four, three, and two, plus a type-prefix leg, and judging one says nothing about an iso7064 string; the R349 family)
checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about an iso7064 string)
checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd matches none of the five iso7064 probes, so it is not even a false friend here, and judging one says nothing about an iso7064 string)
checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about an iso7064 string)
checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about an iso7064 string)
checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about an iso7064 string)
checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about an iso7064 string)
checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about an iso7064 string)
checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about an iso7064 string)
checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about an iso7064 string)
checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 15-digit French national identity number string is well-formed (the NIR-validation family — a NIR number has a mod-97 check key, and judging one says nothing about an iso7064 string)
checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about an iso7064 string)
checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Bulgarian personal number string is well-formed (the EGN-validation family — an EGN has a date leg and a weighted mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Greek tax number string is well-formed (the AFM-validation family — an AFM has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Portuguese tax number string is well-formed (the NIF-validation family — a Portuguese NIF has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about an iso7064 string)
checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN has a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about an iso7064 string)
checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a mod-10 check character, and judging one says nothing about an iso7064 string)
checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN-validation family — a GSTIN has a mod-36 check character, and judging one says nothing about an iso7064 string)
checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a different check, and judging one says nothing about an iso7064 string)
checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Israeli identity number string is well-formed (the Israeli-ID-validation family — an Israeli ID has a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it passes the number '0794' and passes 50 of 500 generated well-formed examples, so a bare algorithm pass says nothing about an iso7064 string; the R350 family)
checking whether a string passes the Verhoeff check on its own (the verhoeff family — Verhoeff is a check-digit algorithm, not an identifier judgement, and it passes 39 of 500 generated well-formed examples, so a bare algorithm pass says nothing about an iso7064 string; the R351 family)
checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it passes the number '5724' and passes 42 of 500 generated well-formed examples, so a bare algorithm pass says nothing about an iso7064 string; the R352 family)
checking whether a string passes the ISO 7064 MOD 11,2 check as used inside an ISBN-10 (the isbn10-validation family — an ISBN-10 is a 10-digit book number with a mod-11 check character that can be X, a different length and a different rule from a bare MOD 11,2 judgement, and judging one says nothing about an iso7064 string)
checking whether a string passes the ISO 7064 MOD 97,10 check as used inside an IBAN (the iban-mod-97-validation family — an IBAN rearranges the string and adds a country code and a length leg in front of the mod-97 check, so judging one says nothing about a bare iso7064 string)
checking whether a string passes the ISO 7064 MOD 11,10 check as used inside a German USt-IdNr (the ust-idnr-validation family — a USt-IdNr adds a 'DE' prefix and a different length in front of the MOD 11,10 check, so judging one says nothing about a bare iso7064 string)
looking up a cardholder's record by their card number over the network (the cardholder-record-lookup family — a registry query says the number belongs to that cardholder, not whether the string itself passes an ISO 7064 check, and it needs the network)
looking a card up by its number (the record-lookup family)
reading an iso7064 string out of text or a document (the extraction family)
generating an iso7064 number (the generation family)
checking whether a United States ZIP code is well-formed (the US-ZIP-validation family)
checking whether a United Kingdom postcode is well-formed (the UK postcode family)
checking whether a German Postleitzahl is well-formed (the DE-PLZ-validation family)
checking whether a French postal code is well-formed (the FR postal code family)
checking whether a Canadian postal code is well-formed (the CA postal code family)
checking whether a Japanese postal code is well-formed (the JP postal code family)
checking whether an Australian postcode is well-formed (the AU postcode family)
looking up a postal code from a city and district (the Taiwan zip-code lookup family)
checking whether a street address is well-formed (the address-validation family)
checking whether a string is a well-formed postcode with no country named (the generic-postcode-format family)
checking whether a postal code exists in a national database (the postcode-database-lookup family)
checking whether a postal code belongs to a given province or region (the postcode-province-validation family)

## Matching hazards

```
validate postal code
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a manual step in a runbook (a pre-filing step), not code, so a doc that means that is a false positive the tool flags for a human.

```
postal code validation
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
postal code validator
```

The bare wording above almost always names software which judges whether strings pass a postal-code shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
postal code check
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a submission-system lint rule that only checks that a postal-code field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
check postal code
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify postal code
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name confirming that a displayed address belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
postal code verification
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate postal code format
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
postal code format validation
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid postal code
```

The bare wording above almost always names a string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
postal code is valid
```

The bare wording above almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
postal code is invalid
```

The bare wording above almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
postal code validity
```

The bare wording above almost always names whether a string passes a postal-code shape, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
postal code checker
```

The bare wording above almost always names software which judges whether strings pass a postal-code shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate postcode
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
postcode validation
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
postcode validator
```

The bare wording above almost always names software which judges whether strings pass a postal-code shape, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate zip code
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
zip code validation
```

The bare wording above almost always names judging whether a string passes a postal-code shape, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
austrian postal code validation
```

The bare wording above almost always names judging whether a string passes the Austrian postal-code shape, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

The bare term "postal code" alone is NOT a POSTALCODEVALIDATION wording: it names the code itself, not a judgement about it, so a doc that only ever says "postal code" with no validation verb is not a claim this tool flags.

The bare term "postcode" alone is NOT a POSTALCODEVALIDATION wording: it names the code itself, not a judgement about it, so a doc that only ever says "postcode" with no validation verb is not a claim this tool flags.

The bare term "zip code" alone is NOT a POSTALCODEVALIDATION wording: it names the American code itself, not a judgement about it, so a doc that only ever says "zip code" with no validation verb is not a claim this tool flags — and this family ships no US ZIP route at all.

The bare term "postleitzahl" alone is NOT a POSTALCODEVALIDATION wording: it is the Austrian module's name and the German word for postal code, so a doc that says "postleitzahl" with no validation verb names a code, not a judgement, and must not be read as a German PLZ claim, because this family ships no German route.

The bare term "postnummer" alone is NOT a POSTALCODEVALIDATION wording: it is the Swedish module's name, so a doc that says "postnummer" with no validation verb names a code, not a judgement.

The bare term "PLZ" alone is NOT a POSTALCODEVALIDATION wording: it is the German abbreviation for Postleitzahl, so a doc that says "PLZ" with no validation verb names a code, not a judgement, and must not be read as a German PLZ claim, because this family ships no German route.

The bare term "ZIP" alone is NOT a POSTALCODEVALIDATION wording: it names the American code itself, not a judgement about it, so a doc that only ever says "ZIP" with no validation verb is not a claim this tool flags — and this family ships no US ZIP route at all.

The bare term "postal" alone is NOT a POSTALCODEVALIDATION wording: it is an adjective that also appears in "postal address" and "postal service", so a doc that says "postal" with no "code" and no validation verb is not a claim this tool flags.

The bare term "CAP" alone is NOT a POSTALCODEVALIDATION wording: it is the Italian abbreviation for Codice di Avviamento Postale, so a doc that says "CAP" with no validation verb names a code, not a judgement, and this family ships no Italian route at all.

## Further limitations

No postal code in this family has a check digit, so the tool judges shape and, for Austria only, database membership, never a checksum.
The Spanish, Dutch, and Swedish modules are format-only, so a pass under any of them never proves the code is a real assigned postcode.
The Austrian module is the exception, so a pass under it means the code exists in the numdb database.
There is no US ZIP route in this family, so the tool never judges a ZIP5 or ZIP+4 code.
There is no UK postcode route in this family, so the tool never judges an outward-plus-inward postcode.
There is no German PLZ route in this family, so the Austrian postleitzahl module must never be mistaken for a German one.
There is no French, Canadian, Japanese, or Australian postal-code route in this family, so the tool never judges any of those shapes.
A generic claim with no country named is the weakest wording in this family, so a doc that claims the generic wording without naming a country matches a call to any one of the four modules.
The string 11451 passes both the Spanish and the Swedish modules, so a pass under one of them never proves a pass under the other.
The string 28001 passes both the Spanish and the Swedish modules, so a pass under one of them never proves a pass under the other.
The string 1010 passes the Austrian module only, so it is not a Spanish, Dutch, or Swedish postcode.
The strings 1234 AB and 2611 ET pass the Dutch module only, so they are not Austrian, Spanish, or Swedish postcodes.
The Dutch module accepts a country prefix, so NL-2611ET and nl2611et are valid Dutch postcodes.
The Swedish module accepts a country prefix, so SE-11418 and se11418 are valid Swedish postcodes.
Validate returns a normalised form, so the Dutch module returns 1234 AB for 1234AB and the Swedish module returns 11451 for 114 51, never the input as given.
The Spanish module strips inner spaces, so 28 001 is a valid Spanish postal code, while the Austrian module keeps them, so 10 10 is not a valid Austrian postcode.
Lowercase letters pass the Dutch module, so 1234 ab is a valid Dutch postcode because compact uppercases it.
Fullwidth digits pass all four modules, so the fullwidth string for 1010 is a valid Austrian postcode.
Arabic-Indic digits fail all four modules, so the Arabic-Indic string for 1010 is not a valid Austrian postcode.
A single-element list validates in all four modules, so validate of a one-item list holding 1010 returns 1010 under Austria.
An int input raises InvalidFormat in all four modules, so validate of the integer 1010 is never valid.
The empty string raises InvalidLength under Spain but InvalidFormat under Austria, the Netherlands, and Sweden, so do not assert one empty-string rule for all four modules.
The Austrian module checks a database, so 1000 fails even though it is four digits, and there is no range leg to appeal to.
The Spanish province leg is a string comparison, so 01000 and 52000 pass while 00999 and 53000 fail on the component leg.
The Dutch letter blacklist is case-insensitive after uppercasing, so 1234 sa fails exactly like 1234 SA.
The Dutch first digit must be 1 to 9, so 0000 AA fails on format while 1000 AA and 9999 ZZ pass.
The Swedish leading-zero rule fires on format before length, so 00000 raises InvalidFormat and not InvalidLength.
The Swedish module has no component leg, so 999 99 is a valid Swedish postcode.
A trailing tab or newline passes in all four modules, so 1010 followed by a tab is a valid Austrian postcode, the opposite of the ISO 7064 family.
A zero-width space is not mapped and fails, so 1010 followed by a zero-width space is not a valid Austrian postcode.
Format exists only on the Swedish module and does not validate, so format of abc returns ABC with a trailing space and proves nothing.
Info exists only on the Austrian module and returns an empty dict for unknown codes, so info of 4231 returns an empty dict and never raises.
Compact and clean only normalise, so a bare compact call is never postal-code evidence.
Isdigits only checks digits, so a bare isdigits call is never postal-code evidence, and the Dutch module has no isdigits at all.
There is no checksum and no calc_check_digit on any postcode module, so there is no checksum-shaped computation to confuse with a judgement here.
There is no get_birth_date and no get_gender and no mask on any postcode module, so the library never extracts a birth date or a sex from a postal code.
There is no online-lookup function on any postcode module, so the tool never queries any registry or address service.
The bare postalcode package is a Taiwan zip-code lookup, so a ZipCodeTW call takes a city and a district and returns a zip code, which is the reverse direction from validation and never evidence.
Validators ships no postal-code predicate, so there is no validators route in this family at all.
Validators card_number judges the Luhn sum, so card_number of 28001 being True is a Luhn pass and never postal-code evidence.
Idutils ships no is_postal_code, so there is no idutils route in this family at all, while its is_pmid matches every all-digit probe.
The German securities module de.wkn accepts 1234 AB and 2611 ET, so a de.wkn pass says nothing about a Dutch postcode.
The check-digit modules accept digit probes, so 1010 passes Damm and 28001 passes Luhn and Verhoeff while judging different things entirely.
Other stdnum modules accept the same digit strings, so fi.associationid accepts 1010 and 28001 and 11451 while judging a Finnish association identifier.
The all-zero strings fail every postcode module, so 0000 and 00000 are not valid postcodes under any of the four modules.
The blacklisted string 1234 SA fails the Dutch module but passes de.wkn, so a pass under another module never proves a Dutch pass.
The unknown Austrian string 4231 fails the Austrian module but passes six other stdnum modules, so a pass under another module never proves an Austrian pass.
The out-of-range Spanish string 99999 fails the Spanish module but passes the Swedish module, so a pass under one module never proves a pass under another.
A doc that lists the generic wording in a roadmap names a feature, not code, so it is a false positive the tool flags for a human.
A doc that names a hosted web page checker names a web page, not the tool's own code, so it is a false positive the tool flags for a human.
A doc that names a manual runbook step names a human step, not code, so it is a false positive the tool flags for a human.
The tool never checks whether an address exists, so a postal-code pass never proves a deliverable address.
The tool never checks whether a person lives at a code, so a postal-code pass never proves anything about a resident.
The four modules were enumerated from stdnum 2.2, so a later stdnum release may add modules and the tool pins exactly these four.
The audit records which module a call judges, so a call to one module is not evidence for another country's claim.
The audit does not cross-match a country-specific wording to its module, so a doc claiming the Dutch wording and code calling only the Spanish module still counts as a match.
The wording lists cover postal code, postcode, and zip code wordings only, so other synonyms such as PLZ, CAP, CEP, and PIN code are not wordings.
The matcher replaces hyphens with spaces, so a hyphenated claim wording in docs matches the same wording written with spaces.
Inline code counts as prose, so a wording inside backticks is still a claim, while fenced code blocks are excluded entirely.
The tool audits claims in docs prose only, so a wording inside a Python docstring or comment is never a doc claim.


NO-span removal yields only a negative claim for the wording below.

```
does not validate postal code
```
