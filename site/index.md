---
title: "Pre-clearance document audit for forwarders | Jeiperd"
description: "Invoice, packing list, B/L and USMCA certificate cross-checked before your broker files, in English or Spanish. 30-day pilot from US$1,500. Book a call."
url: "https://n10-auditoria-predespacho-forwarders.vercel.app/trade-documents/"
lang: "en"
updated: "2026-12-04"
---

## The problem

- About 8% of shipping documents contain errors (FreightWaves).
- Someone on your team retypes and compares the same data across three or four documents, in two languages, often from blurry scans.
- A mismatch found at the border means delays, storage, corrections and, in Mexico, fines that Customs Law art. 178 sets at 130-150% of the omitted taxes (secondary source; confirm your case with your broker).

[FreightWaves](https://www.freightwaves.com/news/how-shipping-document-automation-drives-profitability) · [Mexican Customs Law art. 178 (secondary source)](https://sdv.com.mx/compendio/ley-aduanera/articulo-178/)

## How it works

- Extraction: OCR (Tesseract, runs locally) and a per-document schema; every field gets a confidence score.
- Reconciliation: quantities, weights, packages, values, currency, parties, descriptions and HS codes across invoice, packing list, B/L and USMCA certification, with tolerances your broker sets.
- USMCA check: the 9 minimum data elements (Annex 5-A) and the blanket period. Flags gaps; never certifies.
- Human review: a risk-ordered queue; approve, correct or escalate; every decision logged (who, when, previous value). Export to CSV, JSON or a flat file for your broker's system.

**Only with a partner customs broker.** I only run pilots together with a licensed customs broker who sets the tolerances, reviews the exceptions and keeps the signature. If you don't have one in the loop, we start there.

## Data security

- One isolated environment per client: yours (preferred) or a dedicated VM in the region you choose.
- OCR and extraction run locally; no cloud AI service unless named in the agreement.
- Encrypted in transit and at rest, named accounts, a log of every change.
- Pilot documents deleted within 10 days of the final report, with written confirmation.

## 30-day pilot

100-300 of your past shipments, success metrics agreed and signed on day 0 (field accuracy for digital and scanned, mismatches caught, low-confidence fields reviewed, time saved), and a final report with the measured numbers, including the ones that miss.

## Prices

### Pilot · 30 days

**US$1,500-3,000**

### Implementation

**US$3,000-10,000**

### Usage

**US$0.10-0.50 per document or a monthly volume plan**

### Support

**monthly**

Opening prices to be validated with the first clients.

## Does it pay off for you?

Change the numbers. Defaults are estimates except the 8% error rate (FreightWaves); the cost per error starts at 0 so the default only counts labor. Nothing is sent.

Hours saved / hours today per month—

Labor saved per month—

Errors flagged / errors per month—

Error cost avoided per month—

Service cost per month—

Net per month—

Pilot pays back in—

## Who it is for

Mid-size forwarders and customs brokers in Miami, Houston and Laredo; exporters in Mexico and Dominican free zones; anyone handling mixed English/Spanish shipment documents.

## Industry associations (verified public sites)

- [NCBFAA](https://www.ncbfaa.org/): U.S. national association of customs brokers and forwarders
- [FCBF](https://fcbf.com/): Florida Customs Brokers & Forwarders Association
- [HCBFFA](https://hcbffa.org/): Houston Customs Brokers & Freight Forwarders Association
- [LLUSCBA](https://www.lluscba.org/): Laredo Licensed U.S. Customs Brokers Association
- [ADOZONA](https://adozona.org/): Dominican Association of Free Zones

Listed for market context. No affiliation.

## Pilot package and documents

- [30-day pilot plan and success metrics](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/piloto/PLAN-PILOTO.md)
- [Confidentiality and data processing agreement (draft)](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/piloto/ACUERDO-CONFIDENCIALIDAD-Y-DATOS.md)
- [Final pilot report template](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/piloto/INFORME-FINAL-PLANTILLA.md)
- [Per-client deployment architecture](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/ARQUITECTURA-POR-CLIENTE.md)
- [Customs broker partnership proposal](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/ALIANZA-AGENTE-ADUANAL.md)
- [Discovery interview script](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/GUION-DESCUBRIMIENTO.md)

## Questions

### Do you replace my customs broker?

No. The system flags discrepancies; the broker decides, classifies and signs.

### Do you certify USMCA origin?

No. It checks that the certification has the minimum data elements and matches the invoice. A separate demo module evaluates example origin rules, always to be confirmed by a broker.

### What happens to our documents?

They stay in an isolated environment, are encrypted, and are deleted at the end of the pilot with written confirmation.

### Does it use AI?

The demo uses local OCR plus deterministic rules, no language model. If a client wants a model for unusual layouts, it is named in the agreement and its output still goes through the same review queue.

### How much does a pre-clearance shipment document audit cost for a freight forwarder or customs broker?

The 30-day pilot is US$1,500-3,000, implementation is US$3,000-10,000 and usage is US$0.10-0.50 per document or a monthly volume plan, plus monthly support. These are opening prices to be validated with the first clients.

### What does the 30-day document audit pilot include, and how many shipments do I need to send?

The pilot runs on 100-300 of your past shipments, with success metrics agreed and signed on day 0. It ends with a final report showing the real numbers, including the ones that miss.

### Which fields are cross-checked between the commercial invoice, packing list, B/L and USMCA paperwork?

Quantities, weights, packages, values, currency, parties, descriptions and HS codes, with tolerances your broker sets. The USMCA paperwork is also checked for the 9 minimum data elements and the blanket period.

### Can a document audit read scanned shipping documents in both English and Spanish?

Yes, it reads English or Spanish documents, PDF or scan. In the public P7 demo with fictitious shipments, field accuracy was 99.6% on digital documents and 96.9% on scans, and 100% of low-confidence fields went to human review.

### Do I need a licensed customs broker involved before starting a pre-clearance audit pilot?

Yes. Pilots only run together with a licensed customs broker who sets the tolerances, reviews the exceptions and keeps the signature; if you don't have one in the loop, we start there.

### Can the flagged mismatches be exported into my customs broker's system?

Yes. After the risk-ordered review queue, where each field is approved, corrected or escalated and logged, results export to CSV, JSON or a flat file for your broker's system.

### What do I need to have ready before a 30-day shipment document audit pilot can start?

A signed confidentiality and data processing agreement, a partner customs broker who agrees in writing to review exceptions, a sample of 100 to 300 past shipments, a secure delivery channel and a contact person with about 2 hours a week.

### Should the pilot use shipments that already cleared customs or live ones?

Past, already cleared shipments, ideally ones where the final corrected values are known, so the results can be measured against the truth.

### Can I email the shipment documents for the pilot as attachments?

No. Documents arrive through your own encrypted folder or an SFTP in your environment, never as email attachments.

### What happens week by week during a 30-day document audit pilot?

Week 0: agreement, sample and tolerances set with the broker. Week 1: templates for your 5 most frequent issuers and a first run on 50 sets. Weeks 2 and 3: the rest of the sample and timing. Week 4: final report and deletion.

### Which success metrics are agreed on day 0 of the pilot?

Field accuracy for digital and scanned documents, mismatches caught that the broker confirmed, low-confidence fields sent to review, and time saved. False alarms are reported with examples.

### What targets are proposed for field accuracy in the pilot?

The draft plan proposes at least 97% on digital documents and 90% on scans, 90% of confirmed mismatches caught and 100% of low-confidence fields reviewed. The final targets are agreed and signed with you.

### What if the pilot misses the targets we agreed on?

The final report says so with the real numbers, including the ones that miss, plus what didn't work, such as handwritten fields or stamps over text.

### What does the final pilot report contain?

A five-line summary, the method, results per field, mismatches with false alarms, what didn't work, a recommendation to implement, extend or stop with recalculated ROI, and the deletion record.

### How is time saved measured during the document audit pilot?

Minutes spent typing and checking are timed on 20 document sets before, then compared with the minutes spent in the review queue.

### Does the system file entries with CBP or transmit a pedimento to Mexican customs?

No. Nothing is transmitted to customs from the system: no CBP 7501 entries, pedimentos or DUA. It prepares the review; your broker files.

### Does the pre-clearance audit classify goods under the HS code for me?

No, it doesn't do legal tariff classification. It checks that the HS codes match across documents, and any classification suggestion is support that your broker confirms.

### What are the 9 minimum data elements of a USMCA certification of origin?

Certifier, exporter, producer and importer details, description and HS classification of the goods, origin criterion, blanket period if used, and an authorized signature with date, as set out in Annex 5-A. Your broker confirms how they apply.

### Is there an official form for the USMCA certification of origin?

No, USMCA doesn't require a set form; the certification can go on an invoice or another document as long as it has the minimum data elements. That is why the audit checks the elements, not a layout.

### What is the blanket period on a USMCA certification, and what does the audit check?

It lets one certification cover several shipments of identical goods over a period of up to 12 months. The audit flags a missing period or shipments that fall outside it.

### Who sets the tolerances for weights and values in the document cross-check?

Your customs broker, at the start of the pilot: how much weight or value difference is acceptable and how party names should match.

### How does the system decide which fields go to human review?

Every extracted field gets a confidence score. Fields under the threshold, which is calibrated on the first 50 document sets, go to the review queue along with every mismatch.

### What does the review queue log when someone corrects a field?

Who made the decision, when, and the previous value, for every approval, correction or escalation.

### What OCR does the document audit use, and does it send my files to the cloud?

Tesseract OCR running locally, with a schema per document type. No cloud AI or OCR service is used unless it is named in the agreement.

### Where does the document audit software run for my company?

In one isolated environment per client: on your own server or VM (preferred), or on a dedicated VM in the region you choose. Two clients' documents never share a database, folder or backup.

### When are our shipment documents deleted after the pilot?

Within 10 days of the final report, with written confirmation of the deletion.

### Who keeps the 5-year USMCA records if you process our documents?

You do. The records USMCA requires are kept in your own archive; the provider is not your record keeper.

### Are our shipment documents used to train AI models?

No. Your documents aren't used to train third-party models and aren't published, even anonymized, without written permission.

### What happens if there is a data security incident with our documents?

You are notified within 48 hours of the provider becoming aware of it.

### Shipping documents include names and signatures. How is that personal data handled?

It is treated as personal data under the law that applies, for example Law 172-13 in the Dominican Republic or Mexico's private-sector data protection law, and only processed on your written instructions. This is not legal advice.

### What does 0.4% of scanned fields wrong but auto-accepted mean in the P7 demo?

It is the share of fields on scans that were read wrong yet passed with enough confidence to skip review. It is the number to watch, because those errors don't reach a person.

### How many seeded errors did the P7 demo catch on scanned documents?

98.9% of the errors deliberately seeded into the 150 fictitious document sets were caught on scans. Your pilot measures this on your own documents.

### Are the P7 demo shipments real client data?

No. P7 is a public demo built on 150 fictitious shipments; its numbers come from evaluation sets, not from a client.

### How common are errors in shipping documents?

FreightWaves reports that about 8% of shipping documents contain errors. Your own rate is one of the things a pilot measures.

### What fines can a document mismatch cause at Mexican customs?

A secondary source cites Customs Law art. 178 with fines of 130% to 150% of the omitted taxes. Confirm your specific case with your customs broker; this is not legal advice.

### How can I estimate if a pre-clearance audit pays off for my volume?

Use the calculator on the page: enter documents per month, minutes per document, hourly cost, error rate and prices, and it shows hours saved, net per month and pilot payback. Nothing is sent.

### Why does the ROI calculator start the cost per error at zero?

So the default result counts only labor savings and doesn't inflate the case. If you know what an error costs you in storage, delays or fines, enter it.

### Who is the pre-clearance document audit built for?

Mid-size forwarders and customs brokers in Miami, Houston and Laredo, exporters in Mexico and Dominican free zones, and anyone handling mixed English and Spanish shipment documents.

### Are you affiliated with NCBFAA or other customs broker associations?

No. NCBFAA, FCBF, HCBFFA, LLUSCBA and ADOZONA are listed on the page only for market context, with no affiliation.

### I'm a licensed customs broker. How would a partnership on these pilots work?

You set the tolerances and review the exceptions, keep the signature and bill your review directly to the client at your rate. The client pays for the pilot; a proposal for brokers is published on the page.

### Can the audit handle documents from my suppliers' own invoice templates?

Yes, that is part of week 1: templates are set up for your 5 most frequent document issuers before the first run. Unusual or handwritten layouts are reported in the final report with their numbers.

### What is a packing list versus a commercial invoice, and why cross-check them?

The commercial invoice states what was sold, at what value and in what currency; the packing list states how it is packed, with packages and weights. Quantities and descriptions should match, and when they don't, customs may ask why.

### Why compare the bill of lading against the invoice and packing list?

The B/L records the parties, packages and weights the carrier received. If they differ from the invoice or packing list, the mismatch can surface at the border as a delay or correction.

### How do I pay for the implementation after a successful pilot?

Implementation is quoted at US$3,000 to US$10,000, then usage of US$0.10 to US$0.50 per document or a monthly volume plan, plus monthly support. These are opening prices to be validated with the first clients.

### Is the audit worth it if we already have someone checking documents by hand?

That's the case it is built for: instead of retyping and comparing the same data across 3 or 4 documents, that person reviews only the mismatches and doubtful fields in a queue.

### What is not yet built in the demo that a production deployment needs?

Per-person account login, a database with per-client encryption, tested backups and a tamper-proof audit log. The demo stores reviewer data in the browser.

### Do you work in Spanish with Mexican and Dominican clients?

Yes. The service, the page and the documents are in Spanish and English, and I'm based in the Dominican Republic on UTC-4.

### Can I try the document audit demo before booking a call?

Yes. The public P7 demo is linked from the page, with its code and its real numbers on fictitious shipments.

### Does the audit flag a currency mismatch between the invoice and other documents?

Yes. Currency is one of the cross-checked fields along with values, so a different currency between documents goes to the review queue.

### Who signs the pilot's confidentiality and data agreement, and is it final?

You and the provider sign it; the partner broker signs their own agreement with you. It is a draft that a lawyer in your jurisdiction should review first; it is not legal advice.

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
