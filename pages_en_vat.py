# VAT service pages (EN). Claim log: research/pages_en_vat.md
# Wording rule: we prepare, the client approves and files. Never "we file/submit/represent" (Tax Procedures Law Art 12(2)).
LAW = ("Federal Decree-Law No. 8 of 2017 on VAT and its amendments (Ministry of Finance)", "https://mof.gov.ae/wp-content/uploads/2025/12/Federal-Decree-Law-No.-8-of-2017-and-amendments-en-3.12.25.pdf")
REG = ("VAT Executive Regulation: Cabinet Decision No. 52 of 2017 as amended to 1 October 2026 (FTA)", "https://tax.gov.ae/datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf")
PEN = ("Administrative penalties: Cabinet Decision No. 40 of 2017 as amended by No. 129 of 2025 (Ministry of Finance)", "https://mof.gov.ae/wp-content/uploads/2025/11/Cabinet-Decision-No.-40-of-2017-and-its-amendments-v14.11.25.pdf")
TPL = ("Tax Procedures Law: Federal Decree-Law No. 28 of 2022 as amended to 10 November 2026 (FTA)", "https://tax.gov.ae/datafolder/Files/Pdf/2026/legislation/Federal%20Decree-Law%20No.%2028%20of%202022%20and%20its%20amendments%20-%20for%20publishing%2012%202026.pdf")
TER = ("Tax Procedures Executive Regulation: Cabinet Decision No. 74 of 2023 as amended to 1 April 2026 (FTA)", "https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/Cabinet-Decision-No-74-of-2023-on-Executive-Regulation-of-Tax-Procedures-and-is-amendments-Publishing-01-04-2026.pdf")
D13 = ("FTA Decision No. 13 of 2026 on verifying supplies before deducting input tax", "https://tax.gov.ae/datafolder/Files/Legislation/2026/FTA%20Decision%20No.%2013%20of%202026%20on%20Measures%2018%2008%202026.pdf")
MD256 = ("Ministerial Decision No. 256 of 2026 on the cash payment limit for input tax (Ministry of Finance)", "https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-256-of-2026-On-the-Financial-Threshold-and-Controls-Relating-to-Disallowance-of-Input-Tax-Recovery-Where-the-Consideration-is-Paid-or-Intended-to-be-Paid-in-Cash-en.pdf")
MD244 = ("Ministerial Decision No. 244 of 2025, as amended (FTA, PDF)", "https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/Ministerial%20Decision%20No.%20244%20of%202025%20on%20The%20Implementation%20of%20the%20Electronic%20Invoicing%20System%20-%20publishing%20-%2007%202026.pdf")

PAGES = [
{
    "slug": "vat-services",
    "stage": 3,
    "hero": "dubai-waterfront",
    "title": "VAT Consultant Dubai: Registration, Returns, Refunds",
    "description": "VAT consultant in Dubai for registration, returns, refunds, corrections and deregistration, with the 2026 and 2027 UAE VAT changes in one table.",
    "h1": "VAT consultant in Dubai for the <em>2027</em> rules",
    "lede": "We prepare VAT registrations, returns, refund claims and corrections for you to approve and file. Several VAT rules changed in 2026, and more change in 2027.",
    "blocks": [
        {"type": "table", "h2": "What changes in UAE VAT in 2026 and 2027", "head": ["From", "Change", "What to do"], "rows": [
            ["1 January 2026", "Excess input VAT can be carried forward for five years only. After that the right to it lapses.", "List every VAT credit by the period it came from."],
            ["14 April 2026", "Late payment costs 14% a year, charged monthly. The penalty on a voluntary disclosure is 1% a month of the tax difference.", "Correct known errors early."],
            ["1 October 2026", "You must verify suppliers and supplies before deducting input VAT, and keep a written policy and records.", "Set up a supplier check file."],
            ["1 January 2027", "No input VAT recovery on a supply over AED 100,000 paid in cash. A 12-month limit of AED 1,000,000 also applies.", "Pay large suppliers by bank. Read the <a href=\"@/guides/uae-cash-payment-input-vat-limit/\">cash payment guide</a>."],
            ["1 January and 1 July 2027", "E-invoicing starts for businesses with revenue of AED 50 million or more, then for those below it.", "See <a href=\"@/e-invoicing/\">e-invoicing</a> for provider deadlines."],
        ], "note": "Checked on 29 December 2026 against the texts listed under Sources."},
        {"type": "list", "h2": "What we do", "items": [
            "<a href=\"@/vat-services/registration/\">VAT registration</a>: test the threshold, collect the documents and prepare the EmaraTax application",
            "<a href=\"@/vat-services/filing/\">VAT returns</a>: reconcile sales and purchases and prepare the return for you to approve and file",
            "VAT refunds: check the credit, build the evidence file and prepare the request",
            "Voluntary disclosures: measure the error, draft the explanation and prepare the correction",
            "VAT reviews: test past returns for missed output VAT, blocked input VAT and weak invoices",
            "<a href=\"@/vat-services/deregistration/\">VAT deregistration</a>: prepare the application, the final return and the closing balance",
        ]},
        {"type": "prose", "h2": "Supplier checks before you claim input VAT", "body": [
            "Since 1 October 2026, FTA Decision No. 13 of 2026 lists what to check before you deduct input VAT. It covers the supplier's identity, its place of business, risk signs, the payment terms and the price.",
            "You may skip the checks where a supply is worth less than AED 10,000 before VAT. That exception falls away if your purchases from the same supplier exceeded AED 100,000 over the past 12 months, or are expected to over the next 12. Above AED 375,000 on the same test, you also need a bank's written confirmation that the supplier has an account, and must review public information about the supplier.",
            "The Federal Tax Authority (FTA) may refuse a deduction where the supply was linked to tax evasion and you should have known. If you skipped the checks, the law treats you as someone who should have known.",
        ]},
        {"type": "steps", "h2": "How an engagement runs", "items": [
            ("Tell us where you are", "Not registered, registered and behind, holding a credit, or closing. We confirm which rules apply."),
            ("Send the records", "Trade licence, past returns, sales and purchase ledgers, bank statements and tax invoices."),
            ("See the result first", "You get the figures, the open questions and any penalty exposure before anything is filed."),
            ("Approve and file", "You approve the work and file it in EmaraTax. You keep the working papers."),
        ]},
        {"type": "callout", "title": "When you need a registered tax agent", "body": "If you want an outside adviser to represent you before the FTA, it must be a registered tax agent. You can still use us to prepare the figures and documents. See <a href=\"@/audit-support/\">audit support</a>."},
        {"type": "faq", "h2": "Common questions", "items": [
            ("What does a VAT consultant do?", "A VAT consultant works out whether you must register, how each sale and purchase is treated, and what goes in the return. You remain responsible for the accuracy of the return under the Tax Procedures Law."),
            ("What are the new VAT rules in the UAE for 2026?", "The main ones are the five-year limit on VAT credits, new penalty rates from 14 April 2026 and supplier checks from 1 October 2026. The cash payment limit applies to supplies dated on or after 1 January 2027."),
            ("Has the VAT rate changed?", "No. The standard rate is still 5%."),
            ("How long does a VAT refund take?", "The FTA has 20 business days to decide on the application, or longer if it notifies you. After approval it has 5 business days to start the repayment. It can hold a refund until overdue returns are filed."),
            ("How much do your VAT services cost?", "See <a href=\"@/pricing/\">pricing</a>."),
        ]},
    ],
    "sources": [LAW, REG, PEN, TPL, TER, D13, MD256, MD244],
    "related": ["vat-services/registration", "vat-services/filing", "e-invoicing"],
},
{
    "slug": "vat-services/registration",
    "stage": 0,
    "hero": "emirates-towers",
    "title": "VAT Registration UAE: Threshold, Documents, Deadline",
    "description": "VAT registration in Dubai and the UAE: the AED 375,000 and AED 187,500 thresholds, the 30-day deadline, document checklist and AED 10,000 penalty.",
    "h1": "VAT registration in Dubai and the <em>UAE</em>",
    "lede": "A UAE business must register for VAT once taxable supplies and imports pass AED 375,000 in 12 months, or are expected to in the next 30 days. You then have 30 days to apply.",
    "blocks": [
        {"type": "table", "h2": "Which threshold applies to you", "head": ["", "Mandatory", "Voluntary"], "rows": [
            ["Amount", "Over AED 375,000", "Over AED 187,500"],
            ["Look back", "Previous 12 months", "Previous 12 months"],
            ["Look ahead", "Next 30 days", "Next 30 days"],
            ["What you count", "Taxable supplies, including zero-rated, and imports taxed under the reverse charge", "The same, or your taxable expenses"],
            ["Registration starts", "First day of the month after you became liable. Under the 30-day test, the day you had reasonable grounds to expect it.", "First day of the month after you apply, or an earlier agreed date"],
        ], "note": "Leave out exempt supplies and sales of your own capital assets. The supplies of related parties are added in some cases."},
        {"type": "prose", "h2": "How the 12-month and 30-day tests work", "body": [
            "The 12-month test is a rolling total. It does not follow the calendar year or your financial year. Say your total for the 12 months to the end of February 2027 is AED 362,000. In March 2027 you sell AED 41,000, and the AED 22,000 you sold in March 2026 drops out. The new total is AED 381,000, so you must register.",
            "The 30-day test looks forward. If you sign a contract today and expect to supply AED 400,000 of taxable work within 30 days, you must register now, even with no earlier sales.",
            "If all your supplies are zero-rated, you can ask the FTA for an exception from registration. You have to apply for it.",
        ]},
        {"type": "list", "h2": "Document checklist", "items": [
            "Valid trade licence, with branch licences",
            "Certificate of incorporation, memorandum of association or partnership agreement, if applicable",
            "Commercial registration certificate or another document from the licensing authority",
            "Emirates ID and passport copies of owners and authorised signatories",
            "Power of attorney, if the manager is not named in the memorandum or you add other signatories",
            "Signed and stamped declaration of taxable supplies, with monthly sales since the business started",
            "Evidence of turnover: invoices, purchase orders, contracts or leases",
            "If you register on expenses, at least five VAT invoices with amounts above the threshold",
            "Bank letter with account details (optional) and customs details, if applicable",
        ]},
        {"type": "steps", "h2": "How registration runs", "items": [
            ("Test the threshold", "We build the month-by-month total and find the date you became liable."),
            ("Prepare the file", "We check that names, licence details and turnover figures agree across all documents."),
            ("Approve and apply", "You review the prepared application and submit it on EmaraTax. The FTA charges no fee and estimates 45 minutes to submit."),
            ("Answer questions", "We draft replies for you if the FTA asks for more. It estimates 20 business days from the date it receives a completed application."),
            ("Start charging VAT", "You receive a Tax Registration Number (TRN). We help you set up invoices and prepare the first <a href=\"@/vat-services/filing/\">VAT return</a>."),
        ]},
        {"type": "callout", "title": "Late registration costs more than the penalty", "body": "The penalty for applying late is AED 10,000. You also owe the VAT due on taxable supplies and imports made before you registered. The FTA can register you itself from the date you became liable."},
        {"type": "faq", "h2": "Common questions", "items": [
            ("What is the threshold for mandatory VAT registration in the UAE?", "AED 375,000 of taxable supplies and imports over the previous 12 months, or expected in the next 30 days."),
            ("Do non-residents have to register?", "Yes, if they make taxable supplies in the UAE and nobody else in the UAE is responsible for the VAT. No threshold applies. Registration starts from the date they began making those supplies."),
            ("Is voluntary registration worth it?", "It lets you recover VAT on costs of your taxable business, but you must file returns every period. You cannot apply to deregister within 12 months of a voluntary registration."),
            ("I own several sole establishments. Do I register each one?", "No. The FTA puts all sole establishments of one person under one registration and adds their turnover together. Branches of a company also share one TRN."),
        ]},
    ],
    "sources": [("FTA: VAT Registration service", "https://tax.gov.ae/en/services/vat.registration.aspx"), LAW, REG, PEN],
    "related": ["vat-services", "vat-services/filing", "accounting-services"],
},
{
    "slug": "vat-services/filing",
    "stage": 2,
    "hero": "dubai-skyline",
    "title": "VAT Filing UAE: Due Dates, Penalties and Example",
    "description": "VAT filing in the UAE is due by the 28th day after your tax period ends. See 2026 late filing and payment penalties, a worked return and corrections.",
    "h1": "VAT filing in the <em>UAE</em>",
    "lede": "The FTA must receive your VAT return and payment by the 28th day after the tax period ends. We prepare the return and you approve and file it.",
    "blocks": [
        {"type": "table", "h2": "2027 due dates for calendar quarters", "head": ["Tax period", "Return and payment due"], "rows": [
            ["October to December 2026", "28 January 2027"],
            ["January to March 2027", "28 April 2027"],
            ["April to June 2027", "28 July 2027"],
            ["July to September 2027", "28 October 2027"],
        ], "note": "If the last day is not a business day, the deadline moves to the next one. The standard tax period is three months. The government portal u.ae gives monthly periods for turnover of AED 150 million or more. Check EmaraTax for yours."},
        {"type": "prose", "h2": "What goes in the return, with an example", "body": [
            "The return shows standard-rated sales by emirate, zero-rated and exempt supplies, purchases under the reverse charge, imports, and the expenses you claim input VAT on.",
            "<strong>Example, January to March 2027.</strong> A Dubai company has standard-rated sales of AED 500,000, so output VAT is AED 25,000. Zero-rated exports of AED 80,000 add no VAT. It buys AED 40,000 of software services from abroad under the reverse charge, which adds AED 2,000 of output VAT. Total output VAT is AED 27,000.",
            "Its UAE expenses are AED 120,000 with AED 6,000 of recoverable VAT, and it also recovers the AED 2,000 on the software. Total input VAT is AED 8,000. The company pays AED 27,000 less AED 8,000, which is <strong>AED 19,000</strong>, by 28 April 2027.",
            "It also spent AED 10,000 plus AED 500 VAT on entertaining clients. That AED 500 is blocked, so it stays out of the claim.",
            "Before you claim input VAT, check the supplier and the supply and keep records of the checks. FTA Decision No. 13 of 2026 has required this since 1 October 2026, with an exception for some supplies under AED 10,000. See <a href=\"@/vat-services/\">supplier checks</a>.",
        ]},
        {"type": "table", "h2": "Penalties in force since 14 April 2026", "head": ["What went wrong", "Penalty"], "rows": [
            ["Late return", "AED 1,000. AED 2,000 if repeated within 24 months."],
            ["Late payment", "14% a year on the unpaid tax, charged for each month or part of a month"],
            ["Incorrect return", "AED 500, unless you correct it before the filing deadline or your voluntary disclosure changes no tax"],
            ["Voluntary disclosure of a tax difference", "1% of the difference for each month or part, from the day after the return was due"],
            ["Error not disclosed before an FTA audit notice", "15% of the difference, plus 1% a month"],
        ], "note": "Source: Cabinet Decision No. 40 of 2017, Table 1, as amended by Cabinet Decision No. 129 of 2025."},
        {"type": "callout", "title": "What late payment costs", "body": "Suppose the company above files on time but pays the AED 19,000 on 10 June 2027. The delay covers one full month and part of a second. By our calculation the penalty is AED 19,000 x 14% / 12 x 2, about AED 443."},
        {"type": "steps", "h2": "How to correct a return", "items": [
            ("You underpaid by more than AED 10,000", "Submit a voluntary disclosure within 20 business days of becoming aware of the error."),
            ("You underpaid by AED 10,000 or less", "Correct it in your next available VAT return. If there is no return to use, submit a voluntary disclosure within 20 business days."),
            ("You overpaid", "You may submit a voluntary disclosure. It cannot reduce tax already set by an FTA assessment for that return."),
            ("Check the age of the error", "In general, a voluntary disclosure cannot be submitted more than five years after the end of the tax period."),
        ]},
        {"type": "prose", "h2": "The five-year limit on VAT credits", "body": [
            "If input VAT exceeds output VAT, you can request a refund or carry the credit forward. Since 1 January 2026, a credit lasts five years from the end of the tax period in which it arose. After that you can neither claim it nor use it against tax.",
            "A credit from the period ended 31 March 2022 therefore runs out on 31 March 2027. Transitional relief for credits already past five years was limited to one year from 1 January 2026. The Tax Procedures Law keeps short extra periods for some balances that arise late, such as after an FTA decision.",
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("Do I file if I had no sales?", "Yes. A registered business submits a return for every tax period."),
            ("What VAT cannot be recovered?", "Common examples are client entertainment and cars available for personal use. From 1 January 2027 this also covers <a href=\"@/guides/uae-cash-payment-input-vat-limit/\">large cash purchases</a>."),
            ("What do you need from me each period?", "Sales and purchase ledgers, tax invoices, credit notes, import records and bank statements. Our <a href=\"@/accounting-services/\">accounting service</a> can keep these ready. See <a href=\"@/pricing/\">pricing</a>."),
        ]},
    ],
    "sources": [REG, LAW, PEN, TPL, TER, D13, MD256,
                ("u.ae: Filing a VAT return", "https://u.ae/en/information-and-services/finance-and-investment/taxation/vat/filing-a-tax-return-for-vat"),
                ("FTA: VAT 201 return form manual", "https://tax.gov.ae/DownloadOpenTextFile?fileUrl=en%2FVAT_VAT_Guides%2FVAT_Returns_form%2FProcess_the_VAT_201_returns_form_EN.pdf")],
    "related": ["vat-services", "accounting-services", "audit-support"],
},
{
    "slug": "vat-services/deregistration",
    "stage": 2,
    "hero": "signing-desk",
    "title": "VAT Deregistration UAE: Deadline, Penalty, Documents",
    "description": "VAT deregistration in the UAE: when you must apply, the 20-business-day deadline, penalties up to AED 10,000, the final return and documents by reason.",
    "h1": "VAT deregistration in the <em>UAE</em>",
    "lede": "Apply within 20 business days if you stop making taxable supplies or fall below the AED 187,500 test. Between AED 187,500 and AED 375,000, deregistration is generally your choice.",
    "blocks": [
        {"type": "table", "h2": "Must you deregister, or may you?", "head": ["Your position", "Rule"], "rows": [
            ["You stopped making taxable supplies", "You must apply"],
            ["Taxable supplies over 12 months are below AED 187,500, and you do not expect supplies or taxable expenses above that in the next 30 days", "You must apply"],
            ["Taxable supplies over the past 12 months are below AED 375,000 but not below AED 187,500", "You may apply"],
            ["You registered voluntarily less than 12 months ago", "You cannot choose to deregister yet"],
        ], "note": "VAT law, Articles 21 to 23. The FTA can also deregister a business itself if it no longer qualifies and has not applied."},
        {"type": "callout", "title": "20 or 30 business days?", "body": "Article 14 of the VAT Executive Regulation says 20 business days from the event. The FTA's service page, last updated on 24 September 2026, says 30. Work to 20, because that is the period in the regulation."},
        {"type": "prose", "h2": "The penalty, with an example", "body": [
            "Late deregistration costs AED 1,000, then another AED 1,000 on the same date each month, up to AED 10,000.",
            "Say a shop makes its last taxable sale and closes on 1 February 2027. Counting Monday to Friday with no public holidays, 20 business days end on 1 March 2027. If the owner applies on 10 May, the penalty has been charged on 2 March, 2 April and 2 May. By our count that is AED 3,000.",
        ]},
        {"type": "list", "h2": "Main documents by reason", "items": [
            "<strong>Licence cancelled:</strong> trade licence cancellation certificate, liquidation letter, board resolution and turnover template",
            "<strong>Business licence sold:</strong> sale contract, amended trade licence and turnover template",
            "<strong>Below AED 187,500:</strong> turnover template and a stamped declaration on letterhead that you will not pass the threshold in the next 30 days",
            "<strong>Between AED 187,500 and AED 375,000:</strong> turnover template and a signed, stamped declaration that you will not pass the threshold in the next 30 days",
            "<strong>Only exempt or out-of-scope supplies:</strong> a chart of the business flow showing suppliers, customers and countries. If you apply as below AED 187,500, also the turnover template, a signed and stamped letter and sample invoices",
            "The turnover template is the FTA's form for taxable income and expenses since registration. Sole establishments also give a declaration by the owner",
        ]},
        {"type": "steps", "h2": "From application to certificate", "items": [
            ("Fix the date", "We identify the event that started the 20 business days."),
            ("Clear the account", "We prepare any missing returns for you to file. You settle VAT and penalties, and use any credit before it <a href=\"@/vat-services/filing/\">expires</a>."),
            ("Approve and apply", "You submit the prepared application on EmaraTax, free of charge. The FTA estimates 30 business days from a completed application, and may take 30 more if it asks for documents."),
            ("File the final return", "It is due, with payment, within 28 days of the effective date of deregistration."),
            ("Get the certificate", "The FTA issues it once the final return is approved and all tax and penalties are paid."),
        ]},
        {"type": "prose", "h2": "What the final return must include", "body": [
            "Goods and services that form part of your business assets are treated as supplied just before you deregister. VAT due on them goes in the final return. List stock, equipment and vehicles before you apply.",
            "Deregistering does not cancel earlier obligations. Keep your VAT records for at least five years after the tax period they relate to, and 15 years for real estate records. Audits, disputes and some late filings extend these periods.",
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("What is the penalty for late VAT deregistration in the UAE?", "AED 1,000 when the deadline passes and AED 1,000 each month after that, with a maximum of AED 10,000."),
            ("Does cancelling my trade licence cancel my VAT registration?", "Do not rely on it. The law requires you to apply to the FTA, and the licence cancellation certificate is one of the documents you attach."),
            ("Can I register again later?", "Yes. If you meet the mandatory test again, you must <a href=\"@/vat-services/registration/\">register</a> again."),
        ]},
    ],
    "sources": [("FTA: VAT Deregistration service", "https://tax.gov.ae/en/services/vat.deregistration.aspx"), LAW, REG, PEN, TER, TPL],
    "related": ["vat-services/filing", "vat-services", "audit-support"],
},
]
