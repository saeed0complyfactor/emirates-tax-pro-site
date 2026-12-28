# Accounting, e-invoicing, tax residency certificate and audit support pages. Claims logged in research/pages_en_acc.md.

TPL = ("Tax Procedures Law, Federal Decree-Law No. 28 of 2022 as amended to December 2026 (FTA, PDF)", "https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/Federal%20Decree-Law%20No.%2028%20of%202022%20and%20its%20amendments%20-%20for%20publishing%2012%202026.pdf")
TPL_REG = ("Executive Regulation of the Tax Procedures Law, Cabinet Decision No. 74 of 2023 as amended (FTA, PDF)", "https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/Cabinet-Decision-No-74-of-2023-on-Executive-Regulation-of-Tax-Procedures-and-is-amendments-Publishing-01-04-2026.pdf")
CT_LAW = ("Corporate Tax Law, Federal Decree-Law No. 47 of 2022 as amended (Ministry of Finance, PDF)", "https://mof.gov.ae/wp-content/uploads/2026/01/Federal-Decree-Law-No.-47-of-2022-and-its-amendments-en-v13.1.26.pdf")
COMPANIES = ("Commercial Companies Law, Federal Decree-Law No. 32 of 2021 (UAE Legislation)", "https://uaelegislation.gov.ae/en/legislations/1542")
PENALTIES = ("Cabinet Decision No. 40 of 2017 on tax penalties, as amended (Ministry of Finance, PDF)", "https://mof.gov.ae/wp-content/uploads/2025/11/Cabinet-Decision-No.-40-of-2017-and-its-amendments-v14.11.25.pdf")

PAGES = [
{
    "slug": "accounting-services",
    "stage": 1,
    "hero": "dubai-waterfront",
    "title": "Accounting Services Dubai: Bookkeeping, Payroll, CFO",
    "description": "Monthly bookkeeping, backlog accounting, payroll and management reports for UAE businesses, with books ready for VAT and corporate tax.",
    "h1": "Accounting and bookkeeping services in <em>Dubai</em>",
    "lede": "We keep your books each month, clear any backlog, prepare payroll and report the numbers you need to run the business. The same records support your VAT and corporate tax returns.",
    "blocks": [
        {"type": "list", "h2": "What we do", "items": [
            "<strong>Monthly bookkeeping.</strong> Sales, purchases, expenses, bank reconciliations, and customer and supplier balances.",
            "<strong>Backlog accounting.</strong> Missing months or years rebuilt from bank statements, invoices and contracts, with a list of anything still unsupported.",
            "<strong>Payroll.</strong> Monthly salary calculations and the payment file for you to approve and fund.",
            "<strong>Management reports.</strong> Profit and loss, balance sheet, cash position and overdue invoices.",
            "<strong>Part-time CFO support.</strong> Budgets, cash forecasts, pricing reviews and figures for a bank or investor.",
        ]},
        {"type": "table", "h2": "What you send, and when", "head": ["When", "You send", "We prepare"], "rows": [
            ["Before month end", "New joiners, leavers, unpaid leave and salary changes", "Payroll for your approval, in time for wages due on the 1st"],
            ["First week of the month", "Bank and card statements, sales invoices, supplier bills, receipts", "Posted entries and bank reconciliations"],
            ["After our first review", "Answers to our list of queries and missing documents", "Final month and management report"],
            ["At the end of each VAT period", "Import documents, credit notes and confirmation that all invoices are in", "VAT figures and a draft <a href=\"@/vat-services/filing/\">VAT return</a> for you to approve and file"],
            ["At year end", "Stock count, loan statements, new contracts and asset purchases", "Year-end accounts and a draft <a href=\"@/corporate-tax/filing/\">corporate tax return</a> for you to approve and file"],
        ], "note": "This is our working routine. The wage date in the first row is set by law, and VAT and corporate tax returns have their own legal deadlines."},
        {"type": "table", "h2": "How long to keep your records", "head": ["Record", "Minimum period", "Rule"], "rows": [
            ["Corporate tax records", "7 years after the end of the tax period", "Corporate Tax Law, Article 56"],
            ["VAT records", "5 years after the tax period", "Tax procedures regulation, Article 3"],
            ["VAT records related to real estate", "15 years after the end of the tax period", "VAT regulation, Article 71"],
            ["Company accounting records", "5 years from the end of the financial year", "Commercial Companies Law, Article 26"],
        ], "note": "One document can fall under several rows, so keep it for the longest period. A tax audit or a dispute with the FTA extends the tax procedures period. Failing to keep the records required by the tax procedures rules costs AED 10,000, or AED 20,000 if repeated within 24 months."},
        {"type": "prose", "h2": "Which accounting method can you use?", "body": [
            "For corporate tax, the standard is IFRS. A business with revenue of AED 50 million or less may use IFRS for SMEs.",
            "The cash basis is allowed if revenue is AED 3 million or less. Above that, you need the FTA to accept an application based on exceptional circumstances.",
            "Company law is a separate test. The Commercial Companies Law tells companies under it to apply international accounting standards to their annual accounts, and requires an annual audit for limited liability companies. Check this before you choose the cash basis to save time. See <a href=\"@/audit-support/\">who needs audited accounts</a>.",
        ]},
        {"type": "prose", "h2": "Payroll and the Wage Protection System", "body": [
            "The rules changed on 1 June 2026. Ministerial Resolution No. 340 of 2026 makes wages for each month due on the first day of the next month, for all private sector establishments registered with the Ministry of Human Resources and Emiratisation (MoHRE). January wages are due on 1 February.",
            "An employer counts as compliant if at least 85% of total wages due is transferred by that date. Workers keep their right to the full amount. New work permits are suspended on the fifth day after the due date if the employer has still not complied.",
            "You can delegate wage payment, but MoHRE must receive the delegate's details and a copy of the delegation or contract. The employer stays responsible for paying on time. Free zone employers should check which wage rules their authority applies.",
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("How much do accounting services cost in Dubai?", "It depends mainly on the number of transactions, bank accounts and employees, and on any backlog. See <a href=\"@/pricing/\">pricing</a>."),
            ("Do small businesses need proper books?", "Yes. Anyone conducting a business must keep accounting records under the Tax Procedures Law. Small Business Relief can reduce the tax due, but the records must still support your return."),
            ("Can you fix several years of missing accounts?", "Yes. We start with bank statements, then match invoices and contracts. We tell you which past VAT or corporate tax returns look wrong, so you can decide on corrections."),
            ("Should we stop paying suppliers in cash?", "Large cash payments can cost you input VAT from 1 January 2027. Read the <a href=\"@/guides/uae-cash-payment-input-vat-limit/\">cash payment limits</a> before you pay."),
        ]},
    ],
    "sources": [
        CT_LAW, TPL, TPL_REG, ("Ministerial Decision No. 256 of 2026 on the cash payment limit for input tax (Ministry of Finance)", "https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-256-of-2026-On-the-Financial-Threshold-and-Controls-Relating-to-Disallowance-of-Input-Tax-Recovery-Where-the-Consideration-is-Paid-or-Intended-to-be-Paid-in-Cash-en.pdf"),
        ("VAT Executive Regulation, Cabinet Decision No. 52 of 2017 as amended (Ministry of Finance, PDF)", "https://mof.gov.ae/wp-content/uploads/2026/10/Cabinet-Decision-No.-52-of-2017-of-the-Executive-Regulation-of-Federal-Decree-Law-No-8-of-2017-and-its-amendments_En.pdf"),
        ("Ministerial Decision No. 114 of 2023 on accounting standards (Ministry of Finance, Arabic PDF)", "https://mof.gov.ae/wp-content/uploads/2023/05/%D9%82%D8%B1%D8%A7%D8%B1-%D9%88%D8%B2%D8%A7%D8%B1%D9%8A-%D8%B1%D9%82%D9%85-114-%D9%84%D8%B3%D9%86%D8%A9-2023-%D9%81%D9%8A-%D8%B4%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D8%B9%D8%A7%D9%8A%D9%8A%D8%B1-%D9%88%D8%A7%D9%84%D8%B7%D8%B1%D9%82-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D9%8A%D8%A9-%D9%84%D8%A7%D8%BA%D8%B1%D8%A7%D8%B6-%D8%A7%D9%84%D9%85%D8%B1%D8%B3%D9%88%D9%85-%D8%A8%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%A7%D8%AA%D8%AD%D8%A7%D8%AF%D9%8A-%D8%B1%D9%82%D9%85-47-%D9%84%D8%B3%D9%86%D8%A9-2022-%D9%81%D9%8A-%D8%B4%D8%A7%D9%86-%D8%A7%D9%84%D8%B6%D8%B1%D9%8A%D8%A8%D8%A9-%D8%B9%D9%84%D9%89-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%A7%D8%B9%D9%85%D8%A7%D9%84.pdf"),
        ("Ministerial Resolution No. 340 of 2026 on the Wage Protection System (MoHRE, PDF)", "https://www.mohre.gov.ae/assets/download/9e530b2e/Ministerial%20Resolution%20No.%200340%20of%202026.pdf.aspx"),
        COMPANIES, PENALTIES,
    ],
    "related": ["vat-services/filing", "audit-support", "e-invoicing"],
},
{
    "slug": "e-invoicing",
    "stage": 1,
    "hero": "downtown-dubai",
    "title": "E-Invoicing UAE: Setup, Provider Choice and Testing",
    "description": "Get ready for UAE e-invoicing: a readiness check, provider comparison, data clean-up and test plan. Transmission is by MoF-accredited providers only.",
    "h1": "Get ready for <em>e-invoicing</em> in the UAE",
    "lede": "We check whether you are in scope, clean up your invoice data, help you compare providers and plan the testing. An Accredited Service Provider then transmits your e-invoices.",
    "blocks": [
        {"type": "callout", "title": "We are not an Accredited Service Provider", "body": "Only providers accredited by the Ministry of Finance can transmit e-invoices through the UAE system. You sign a contract with one of them directly. Our work covers the preparation around that contract."},
        {"type": "prose", "h2": "Start with your date", "body": [
            "Your deadline depends on your revenue and who you sell to. If you are in scope with revenue under AED 50 million, you must appoint a provider by 31 March 2027 and start on 1 July 2027. If your revenue is AED 50 million or more, the date to appoint a provider was 30 October 2026 and the start date is 1 January 2027. Our <a href=\"@/guides/e-invoicing-uae-small-business/\">e-invoicing deadlines guide</a> covers the full timetable, exclusions and fines.",
        ]},
        {"type": "steps", "h2": "What we do", "items": [
            ("Readiness check", "We review your customers, transaction types and invoicing software. You get a list of what is in scope and which required data your system cannot produce yet."),
            ("Provider comparison", "We put your shortlist in one table: software connection, support, data storage, security and full cost. You choose and sign."),
            ("Data clean-up", "We correct customer and supplier names, addresses and tax numbers, then match your invoice fields and tax categories to the published requirements."),
            ("Onboarding support", "The account admin of your business starts onboarding in EmaraTax, the FTA portal, and picks the provider there. We prepare the details and guide you through the steps."),
            ("Testing", "We write the test cases, check the results against your books and list errors for you and the provider to fix."),
        ]},
        {"type": "table", "h2": "Questions to ask each provider", "head": ["Topic", "Ask", "Why it matters"], "rows": [
            ["Accreditation", "Are you on the ministry's current list, under this company name?", "The list showed more than 90 providers when we checked on 29 December 2026"],
            ["Software", "Do you connect to our accounting system today, or is custom work needed?", "Custom work adds cost and time"],
            ["Price", "What do we pay after the free allowance?", "Providers must give each end user 100 free invoice exchanges a year from the contract date"],
            ["Records", "How do we retrieve invoices, and what happens if we leave?", "You must keep the data for the legal period and produce it when the FTA asks"],
            ["Support", "Who answers when an invoice fails, and how quickly?", "Failed invoices still have legal deadlines"],
        ]},
        {"type": "list", "h2": "Six things to test before you go live", "items": [
            "Your system sends invoice data to the provider.",
            "The provider issues the invoice to the buyer.",
            "You receive the message saying the exchange succeeded or failed.",
            "You receive a supplier's e-invoice through the provider.",
            "The provider reports the required tax data to the FTA.",
            "You receive the message saying the tax data reporting succeeded or failed.",
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("Do I need a tax number if I am not registered for VAT?", "Yes, if you are in scope. You need a Tax Identification Number (TIN), which you can generate through EmaraTax. If you already have an FTA tax registration number, your TIN is its first 10 digits."),
            ("Can a tax group use one provider setup?", "No. Each member onboards with its own TIN. Members may choose different providers."),
            ("Can I use two providers?", "The ministry's guidelines say each business should onboard with only one provider for all its e-invoicing."),
            ("What if our company details change later?", "Tell your provider in writing within five business days of the FTA confirming the change."),
            ("What does setup cost?", "Your provider charges its own fee. For our preparation work, see <a href=\"@/pricing/\">pricing</a>."),
        ]},
    ],
    "sources": [
        ("UAE Electronic Invoicing Guidelines (Ministry of Finance, PDF)", "https://mof.gov.ae/wp-content/uploads/2026/10/UAE-Electronic-Invoicing-Guidelines_En.pdf"),
        ("List of Accredited Service Providers (Ministry of Finance)", "https://mof.gov.ae/en/about-us/initiatives/einvoicing/einvoicing-accredited-service-providers-asps/"),
        ("Considerations for Selecting an Accredited Service Provider (Ministry of Finance, PDF)", "https://mof.gov.ae/wp-content/uploads/2026/10/Considerations-for-selecting-an-Accredited-Service-Provider.pdf"),
        ("Ministerial Decision No. 243 of 2025, consolidated (Ministry of Finance, PDF)", "https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-243-of-2025-and-its-amendments-%E2%80%93-Consolidated-version-En.pdf"),
        ("Ministerial Decision No. 244 of 2025, as amended (FTA, PDF)", "https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/Ministerial%20Decision%20No.%20244%20of%202025%20on%20The%20Implementation%20of%20the%20Electronic%20Invoicing%20System%20-%20publishing%20-%2007%202026.pdf"),
    ],
    "related": ["accounting-services", "vat-services", "pricing"],
},
{
    "slug": "tax-residency-certificate",
    "stage": 3,
    "hero": "abu-dhabi-coast",
    "title": "Tax Residency Certificate UAE: Who Qualifies and Fees",
    "description": "Who can get a UAE tax residency certificate, treaty or domestic use, the documents to prepare, FTA fees from AED 550 and how the application works.",
    "h1": "UAE <em>tax residency</em> certificate",
    "lede": "The Federal Tax Authority (FTA) issues this certificate to individuals and companies that are tax resident in the UAE. We check whether you qualify and prepare the application for you to approve and submit.",
    "blocks": [
        {"type": "table", "h2": "Treaty or domestic certificate?", "head": ["", "Treaty certificate", "Domestic certificate"], "rows": [
            ["Used for", "Claiming benefits under a double tax agreement between the UAE and one named country", "Any purpose other than a double tax agreement"],
            ["Test you must meet", "The residence article of that agreement, plus UAE rules where it refers to them", "Cabinet Decision No. 85 of 2022"],
            ["Period covered", "A tax period or another 12-month period you select", "The same"],
        ], "note": "Ask the foreign tax office or payer which certificate it needs, for which 12 months, and whether it wants its own form stamped. The FTA can stamp a foreign form for the same country and period."},
        {"type": "list", "h2": "Which individuals qualify?", "items": [
            "<strong>183 days or more.</strong> You were physically in the UAE for at least 183 days in the relevant 12 months.",
            "<strong>90 days or more.</strong> You were here for at least 90 days, you are a UAE or GCC national or hold a valid residence permit, and you have a permanent home, a job or a business in the UAE.",
            "<strong>Main home and interests.</strong> Your usual or primary home and the centre of your financial and personal interests are both in the UAE.",
            "You need to meet one of the three for a domestic certificate. Part of a day counts as a full day, and the days do not have to be consecutive.",
        ]},
        {"type": "prose", "h2": "Which companies qualify?", "body": [
            "A company incorporated in the UAE, including in a free zone, is generally resident under domestic law. A company incorporated abroad can also be resident if it is effectively managed and controlled in the UAE. A company must have been established for at least 12 months before it applies.",
            "Branches of foreign companies and offshore companies are not eligible. A corporate tax group cannot apply as a group, so each member applies for itself.",
            "A company can apply three months into the period it selects, or any time after the period ends. An individual can apply as soon as the test is met.",
        ]},
        {"type": "table", "h2": "Documents to prepare", "head": ["Applicant", "Documents"], "rows": [
            ["Individual, 183 days", "Emirates ID or passport, with an official entry and exit report"],
            ["Individual, 90 to 182 days", "Emirates ID, passport, entry and exit report, and proof of a UAE job, business or permanent home"],
            ["Individual, main home and interests", "Emirates ID, passport, entry and exit report, proof of your home and your financial and personal interests, and source of income if applicable"],
            ["Individual, treaty certificate", "Passport, Emirates ID, entry and exit report, proof of UAE income if applicable, and anything the agreement itself requires"],
            ["Company", "Valid licence, lease, certificate of incorporation, memorandum of association, signatory's ID, passport and authority, corporate tax number if available, and proof of management in the UAE where applicable"],
        ], "note": "For a treaty certificate, a company's memorandum of association must be certified."},
        {"type": "table", "h2": "FTA fees", "head": ["Applicant", "Submission", "Review and e-certificate", "Total"], "rows": [
            ["Person or company with a corporate tax number", "AED 50", "AED 500", "AED 550"],
            ["Individual without a corporate tax number", "AED 50", "AED 1,000", "AED 1,050"],
            ["Company without a corporate tax number", "AED 50", "AED 1,750", "AED 1,800"],
        ], "note": "Published by the FTA, checked on 29 December 2026. Each printed copy adds AED 250. Fees are not refunded if the application is rejected. Our own fee is separate: see <a href=\"@/pricing/\">pricing</a>."},
        {"type": "steps", "h2": "How the application works", "items": [
            ("Confirm the route", "We check the purpose, the country, the 12-month period and the test you meet."),
            ("Prepare the file", "We check your day count against the entry and exit report and review each document for gaps."),
            ("You approve, pay and submit", "The application goes through your own EmaraTax account, under other services."),
            ("FTA review", "The FTA's published time is 10 business days from a complete application. Printed copies and foreign forms take extra time."),
            ("Download", "The certificate is emailed to you and can be downloaded. Anyone who receives it can verify it online."),
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("How long is the certificate valid?", "It covers the 12-month period you select. It cannot cover a future period or more than 12 months, so you apply again for each new period."),
            ("Does a UAE certificate end my tax residence in another country?", "Not by itself. Each country applies its own rules, and a double tax agreement may decide between two claims. Take advice in the other country."),
            ("Do I need corporate tax registration first?", "The FTA accepts applications without a corporate tax number, at a higher fee. For a treaty claim, the other country may expect your company to be registered. See <a href=\"@/corporate-tax/registration/\">corporate tax registration</a>."),
        ]},
    ],
    "sources": [
        ("Issuance of a Tax Residency Certificate: fees, documents and steps (FTA)", "https://www.tax.gov.ae/en/services/issuance.of.tax.certificates.aspx"),
        ("Tax Resident and Tax Residency Certificate guide, TPGTR1, covering Cabinet Decision No. 85 of 2022 and Ministerial Decision No. 27 of 2023 (FTA, PDF)", "https://tax.gov.ae/Datafolder/Files/Guides/VAT/VAT%20Guides/Tax-Resident-and-TRC--18-10-2024.pdf"),
        ("International treaties dashboard (Ministry of Finance)", "https://mof.gov.ae/en/open-data/international-treaties-dashboard"),
    ],
    "related": ["corporate-tax/registration", "corporate-tax", "accounting-services"],
},
{
    "slug": "audit-support",
    "stage": 4,
    "hero": "dubai-skyline",
    "title": "Audit Support UAE: Audit Files and FTA Tax Audits",
    "description": "Who needs audited accounts in the UAE, how to prepare the audit file, what happens in an FTA tax audit, and the 40-business-day limit to dispute a penalty.",
    "h1": "Audit <em>support</em> in the UAE",
    "lede": "We prepare your accounts and evidence for your auditor or for a Federal Tax Authority (FTA) tax audit, and draft your case if you want to dispute a penalty.",
    "blocks": [
        {"type": "callout", "title": "Who signs and who represents you", "body": "We are not your auditor. The statutory audit is done by an independent licensed auditor. You can deal with the FTA yourself. If you want an outside adviser to represent you before the FTA, it must be a registered tax agent."},
        {"type": "table", "h2": "Who needs audited accounts?", "head": ["Business", "Requirement", "Rule"], "rows": [
            ["Limited liability or joint stock company under the Commercial Companies Law", "An audit every year. The article sets no minimum revenue", "Federal Decree-Law No. 32 of 2021, Article 27"],
            ["Taxable person with revenue above AED 50 million", "Audited financial statements for corporate tax", "Ministerial Decision No. 84 of 2025"],
            ["Qualifying free zone person", "Audited financial statements for corporate tax, whatever its revenue", "Ministerial Decision No. 84 of 2025"],
            ["Corporate tax group", "Audited special purpose financial statements", "Ministerial Decision No. 84 of 2025"],
        ], "note": "The corporate tax rules apply to tax periods starting on or after 1 January 2025. Free zones set their own filing rules, so check with your authority."},
        {"type": "list", "h2": "The audit file we prepare", "items": [
            "Trial balance, general ledger and draft financial statements",
            "Bank reconciliations and statements for every account",
            "Customer and supplier balances with ageing",
            "Fixed asset register with purchase invoices",
            "Stock count and valuation",
            "Payroll records and end-of-service calculations",
            "Loans, leases, major contracts and related-party balances",
            "VAT and corporate tax returns matched to the ledger",
        ]},
        {"type": "steps", "h2": "What happens in an FTA tax audit", "items": [
            ("Notice", "The FTA must give at least 10 business days' notice. It can visit without notice in limited cases, such as serious grounds to suspect tax evasion."),
            ("Preparation", "We match returns to your books, collect invoices and contracts, and list weak points. The FTA can ask for tax records in Arabic."),
            ("The audit", "Auditors may inspect records and accounting systems and take copies or originals. You can attend an audit held outside the FTA's offices."),
            ("Results", "The FTA must tell you the result within 10 business days of the audit ending. You then have 20 business days to request the documents behind the assessment."),
        ]},
        {"type": "prose", "h2": "Correct errors before the notice arrives", "body": [
            "Timing changes the penalty. Take a VAT return that understated tax by AED 40,000, corrected through a voluntary disclosure exactly five months after the return was due.",
            "Disclosed before an audit notice, the penalty is 1% a month: AED 2,000. Disclosed after the notice, a fixed 15% is added: AED 6,000 plus AED 2,000, or AED 8,000. The tax itself is still due, and paying it late can bring a separate penalty.",
            "The FTA can generally open an audit up to five years after the end of the tax period. The limit is 15 years for tax evasion or a failure to register.",
        ]},
        {"type": "table", "h2": "Deadlines to dispute a tax decision", "head": ["Step", "Your deadline", "Decision due"], "rows": [
            ["Reconsideration request to the FTA", "40 business days from notice of the decision", "40 business days, then up to 5 more to tell you"],
            ["Objection to the Tax Disputes Resolution Committee", "40 business days from the FTA's reply. The tax must be paid in full first", "20 business days"],
            ["Appeal to the court, only if the tax and penalties in dispute total more than AED 100,000", "40 business days from notice of the committee's decision. The tax must be paid in full, and at least 50% of the penalties paid or covered by a bank guarantee", "Set by the court"],
        ], "note": "Example: you are notified on Monday 4 January 2027. With no public holidays in between, day 40 is Monday 1 March 2027. The FTA can extend its own decision by 20 business days and the committee by 60. For a tax assessment you can first ask the FTA for a review, also within 40 business days."},
        {"type": "faq", "h2": "Common questions", "items": [
            ("How do I apply for a penalty reconsideration?", "You submit it in EmaraTax, free of charge, with your reasons and evidence. We prepare the draft and the evidence file. The FTA accepts requests from you, your legal representative or your registered tax agent, and does not accept them from other tax advisers."),
            ("Can I hold back evidence until the reconsideration?", "Avoid it. The FTA may accept evidence you did not provide during the audit only if you had reasonable grounds for not providing it."),
            ("Is an audit mandatory for free zone companies?", "It is for a qualifying free zone person. Others should check their revenue against the AED 50 million test and read their free zone's own rules."),
            ("Can you sign our audit report?", "No. An independent licensed auditor signs it. We prepare the file and answer the auditor's accounting queries. See <a href=\"@/pricing/\">pricing</a>, or read about <a href=\"@/accounting-services/\">monthly accounting</a>."),
        ]},
    ],
    "sources": [
        ("Ministerial Decision No. 84 of 2025 on Audited Financial Statements (Ministry of Finance, PDF)", "https://mof.gov.ae/wp-content/uploads/2025/04/Ministerial-Decision-No.-84-of-2025-on-Audited-Financial-Statements.pdf"),
        COMPANIES, TPL, TPL_REG, PENALTIES,
        ("Reconsideration Request service (FTA)", "https://tax.gov.ae/en/services/reconsideration.request.aspx"),
    ],
    "related": ["accounting-services", "corporate-tax/filing", "corporate-tax"],
},
]
