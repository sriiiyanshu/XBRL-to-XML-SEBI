# SEBI BRSR XML Generator

This is a vibe coded project that deals with making .xml files that are accepted by SEBI to generate their BRSR reports ([report](https://www.sebi.gov.in/sebi_data/commondocs/may-2021/Business%20responsibility%20and%20sustainability%20reporting%20by%20listed%20entitiesAnnexure1_p.PDF)) for the companies.

Generally, it is done using MS Excel Spreadsheet which is provided by SEBI. ([download](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING%20%282%29.xlsm))

Doing this can be a tedious and slow task especially if done in scale.

To do this in a large scale, we will need to bypass MS Excel while also keeping in mind the rules or taxonomy SEBI provides that should be strictly ne adhered to. ([reference](https://www.nseindia.com/static/companies-listing/xbrl-information)).

## PHASE 1 Building the Application

1. Getting the taxonomy for xbrl. ([download](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING.zip))

2. Loading the schema and fields required for generating xbrl into the database.

3. Getting an already existing xbrl file from [NSE](https://www.nseindia.com/companies-listing/corporate-filings-bussiness-sustainabilitiy-reports).

4. Extracting data from the Golden Sample into database, that would be used to verify if the application really works.

5. Validating the extracted data with various taxonomy rules such as pattern matching, math, formatting etc.

6. Generating the output xml file

7. Validating the xml file for any formatting issues.

8. Comparing it with the Golden Sample for quality.

**This was tested upon vaious reports for it's output quality**



