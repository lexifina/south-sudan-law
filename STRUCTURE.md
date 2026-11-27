# Structure

| Folder | What it holds |
| --- | --- |
| `constitution/` | The Transitional Constitution of the Republic of South Sudan, 2011 (`art-001.md` is Article 1) |
| `acts/<year>/<NNN>-<slug>/` | An Act as enacted, by its year and Act number, e.g. `acts/2008/009-penal-code/` (the Penal Code Act, 2008, Act 9 of 2008); `acts/<year>/<slug>/` when the print gives no number |
| `subsidiary/<year>/<slug>/` | Regulations and orders made under an Act |

Each act folder holds one file per section (`sec-005.md` is section 5), the enacting formula (`preamble.md`),
each schedule (`schedule-*.md`) and the President's assent (`assent.md`) where the print has them, and a `README.md`
listing its parts, chapters and sections. No folder holds more than 1,000 entries. Acts of Southern Sudan
(2005 to 2011) stay law in South Sudan under Article 200 of the Transitional Constitution and are filed by the year
they were made.

## Dates

Each version is one commit, dated 12:00 Africa/Juba on the day it took effect, which its `In-force:` trailer
repeats. These acts come into force on the President's signature (section 1 of each); `In-force-basis:` says where
that day comes from:

- `signature`: the day printed in the act itself (the gazette's "Signed on" margin note, or the assent page);
- `faolex-record`: the signature day FAOLEX's record of the act gives;
- `gazette-publication`: the day of the Acts Supplement that printed the act, when the print does not date the
  signature: the act was in force by that day at the latest;
- `issue`: for regulations, orders and circulars that come into force on signature or issue, the day the print
  says it was issued or signed (e.g. "Issued by the National Communications Authority on 29th December, 2016").

Regulations and other instruments made under an Act are read from the issuing body's own site (the National
Communication Authority, the Bank of South Sudan, the Ministry of Petroleum); where the body no longer serves an old
link, from the Internet Archive's capture of that link (the commit's `Retrieved-via:` trailer). A short instrument
without numbered sections is kept whole in `text.md`.

An act with none of these is held back (below). No date in this repository is the day we downloaded anything.

## Text

The text is each PDF's own text layer, read with PyMuPDF: no OCR of ours. Where the print is a scan with the
publisher's text layer, the commit says so (`Text-source: publisher OCR`). Acts read from FAOLEX's copy of the
official print carry `Source-status: secondary copy (FAOLEX, <record>)`.

## Held back

Read, but not committed:

| Act | Why | Source |
| --- | --- | --- |
| Advocates Act, 2013 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Advocates-Act-55-of-2013.pdf> |
| Agricultural Technology Training Centre Act, 2004 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd151997.pdf> |
| Agricultural Training Centre Act, 2004 | layout not recognised (0 sections read) | <https://faolex.fao.org/docs/pdf/ssd151998.pdf> |
| Anti Money Laundering and Counter Terrorist Financing Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Anti-Money-Laundering-and-Counter-Terrorist-Financing-Act-29-of-2012.pdf> |
| Appropriation Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Appropriation-Act-2012.pdf> |
| Banking Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Banking-Act-22-of-2012.pdf> |
| Civil Aviation Authority Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Civil-Aviation-Authority-Act-34-of-2012.pdf> |
| Civil Service Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Civil-Service-Act-2011.pdf> |
| Co Operative Societies Act, 2003 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd152288.pdf> |
| Code of Civil Procedure Act, 2007 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Code-of-Civil-Procedure-Act-2007.pdf> |
| Crops Training Centre Act, 2004 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd163054.pdf> |
| Diplomatic and Consular Service Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Diplomatic-and-Consular-Service-Act-29-of-2011.pdf> |
| Engineering Council Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Engineering-Council-Act-32-of-2012.pdf> |
| Establishment Order Number 36 2015 Ad, 1978 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd1944.pdf> |
| Foreign Exchange Business Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Foreign-Exchange-Business-Act-23-of-2012.pdf> |
| Forestry Commission Act, 2003 | layout not recognised (0 sections read) | <https://faolex.fao.org/docs/pdf/ssd78775.pdf> |
| Geneva Convention Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Geneva-Convention-Act-21-of-2012.pdf> |
| Higher Education Act, 2012 | layout not recognised (0 sections read) | <https://mojca.gov.ss/wp-content/uploads/2023/03/Higher-Education-Act-2012.pdf> |
| IMF and World Bank Group Institutions Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/IMF-and-World-Bank-Group-Institutions-Act-2011.pdf> |
| Insolvency Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Insolvency-Act-13-of-2011.pdf> |
| Interim Constitution of Southern Sudan, 2005 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Interim-Constitution-of-Southern-Sudan-2005.pdf> |
| Investment Act, 2004 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd151999.pdf> |
| Investment Promotion Act, 2009 | layout not recognised (0 sections read) | <https://mojca.gov.ss/wp-content/uploads/2023/03/Investment-Promotion-Act-2009.pdf> |
| Judicial Circular No, 2007 | scan without a usable text layer | <https://mojca.gov.ss/wp-content/uploads/2023/03/Judicial-Circular-No-1-of-2007.pdf> |
| Judicial Service Council Act, 2008 | layout not recognised (0 sections read) | <https://mojca.gov.ss/wp-content/uploads/2023/03/Judicial-Service-Council-Act-2008.pdf> |
| Land Act, 2009 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Land-Act-2009.pdf> |
| Legal Training Institute Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Legal-Training-Institute-Act-27-of-2012.pdf> |
| Local Government Act, 2009 | layout not recognised (0 sections read) | <https://mojca.gov.ss/wp-content/uploads/2023/03/Local-Government-Act-2009.pdf> |
| NGO Act Regulations, 2016 | layout not recognised (0 sections read) | <https://mojca.gov.ss/wp-content/uploads/2023/03/NGO-Act-Regulations_2016.pdf> |
| National Communication Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/National-Communication-Act-24-of-2012.pdf> |
| National Elections Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/National-Elections-Act-39-of-2012.pdf> |
| National Security Service Act, 2014 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/National-Security-Service-Act-2014.pdf> |
| New Sudan Public Corporation Act, 2003 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd152000.pdf> |
| Ngos Registration Procedures and Regulations, 2016 | layout not recognised (0 sections read) | <https://faolex.fao.org/docs/pdf/ssd220310E.pdf> |
| Non Governmental Organisations Act, 2016 | sections out of order (5 gaps in 16) | <https://faolex.fao.org/docs/pdf/ssd173028.pdf> |
| Non Governmental Organizations Act, 2003 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd152005.pdf> |
| Presidential Order for Establishment of 28 States, 2017 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd182370.pdf> |
| Public Financial Management and Accountability Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Public-Financial-Management-and-Accountability-Act-2011.pdf> |
| Public Grievances Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Public-Grievances-Act-2011.pdf> |
| Public Procurement and Disposal of Assets Act, 2018 | layout not recognised (2 sections read) | <https://faolex.fao.org/docs/pdf/ssd220644E.pdf> |
| Refugee Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Refugee-Act-20-of-2012.pdf> |
| Right of Access to Information Act, 2013 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd182371.pdf> |
| South Sudan Human Rights Commission Act, 2009 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/South-Sudan-Human-Rights-Commission-Act-2009.pdf> |
| South Sudan Red Cross Society Act, 2012 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/South-Sudan-Red-Cross-Society-Act-32-of-2012.pdf> |
| Southern Sudan Anti Corruption Commission Act, 2009 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Southern-Sudan-Anti-Corruption-Commission-Act-2009.pdf> |
| Southern Sudan Electricity Corporation Act, 2011 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd231372E.pdf> |
| Southern Sudan Employees Justice Chamber Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Southern-Sudan-Employees-Justice-Chamber-Act-2011.pdf> |
| Southern Sudan Police Service Act, 2009 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Southern-Sudan-Police-Service-Act-2009.pdf> |
| Southern Sudan Roads Authority Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Southern-Sudan-Roads-Authority-Act-2011.pdf> |
| Southern Sudan War Disabled Widows and Orphans Commission Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Southern-Sudan-War-Disabled-Widows-and-Orphans-Commission-Act-2011.pdf> |
| Sudan Peoples Liberation Army Amendment Act, 2009 | layout not recognised (0 sections read) | <https://mojca.gov.ss/wp-content/uploads/2023/03/Sudan-Peoples-Liberation-Army-Amendment-Act-2009.pdf> |
| Taxation Act, 2009 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Taxation-Act-2009.pdf> |
| Taxation Amendment Act, 2011 | no signature or commencement day in the print or its records | <https://mojca.gov.ss/wp-content/uploads/2023/03/Taxation-Amendment-Act-2011.pdf> |
| Timber Utilization and Management Act, 2003 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd78774.pdf> |
| Wild Life Conservation and National Parks Act, 2003 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd152460.pdf> |
| Wildlife Forces Act, 2003 | no signature or commencement day in the print or its records | <https://faolex.fao.org/docs/pdf/ssd152289.pdf> |
