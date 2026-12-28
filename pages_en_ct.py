LAW = ("Federal Decree-Law No. 47 of 2022 and its amendments (Ministry of Finance)", "https://mof.gov.ae/wp-content/uploads/2026/01/Federal-Decree-Law-No.-47-of-2022-and-its-amendments-en-v13.1.26.pdf")
RATES = ("Cabinet Decision No. 116 of 2022: 0% and 9% bands", "https://mof.gov.ae/wp-content/uploads/2023/04/Cabinet-Decision-No-116-of-2022-on-the-annual-Taxable-Income-subject-to-Corporate-Tax.pdf")
PENALTIES = ("Cabinet Decision No. 75 of 2023 and its amendments: penalties", "https://mof.gov.ae/wp-content/uploads/2024/03/Cabinet-Decision-No.-75-of-2023-and-its-amendments-on-the-Administrative-Penalties-for-Violations-Related-to-the-Application-of-Federal-Decree-Law-No.-47-of-2022.pdf")
TIMELINE = ("FTA Decision No. 3 of 2024: registration timeline", "https://tax.gov.ae/Datafolder/Files/Legislation/FTA%20Decision%20No.%203%20of%202024%20on%20Registration%20Timeline%20for%20Corporate%20Tax%20-%20For%20publishing.pdf")
SERVICE = ("FTA: Corporate Tax Registration service", "https://tax.gov.ae/en/services/corporate.tax.registration.aspx")
AUDIT = ("Ministerial Decision No. 84 of 2025: audited financial statements", "https://mof.gov.ae/wp-content/uploads/2025/04/Ministerial-Decision-No.-84-of-2025-on-Audited-Financial-Statements.pdf")
RETURN_GUIDE = ("FTA Tax Returns guide (CTGTXR1)", "https://www.tax.gov.ae/Datafolder/Files/Guides/CT/CT-Returns-EN-11-11-2024.pdf")
DIRECTIVE = ("FTA Directive No. 9 of 2026: Revenue and Turnover with Related Parties", "https://tax.gov.ae/Datafolder/Files/Legislation/2026/2026-09%20-%20%20CT%20-%20Revenue%20and%20Turnover%20for%20transactions%20with%20Related%20Parties.pdf")
FREE_ZONE = ("Ministerial Decision No. 229 of 2025: qualifying activities", "https://mof.gov.ae/wp-content/uploads/2025/09/EN-Ministerial-Decision-No.-229-of-2025-Regarding-Qualifying-Activities-and-Excluded-Activities.pdf")
SBR = ("Ministerial Decision No. 131 of 2026: Small Business Relief extension", "https://mof.gov.ae/wp-content/uploads/2026/08/Ministerial-Decision-No.-131-of-2026-Amending-Certain-Provisions-of-Ministerial-Decision-No.-73-of-2023-on-Small-Business-Relief-for-the-Purposes-of-Federal-Decree-Law-No.-47-of-2022-EN.pdf")
PROCEDURES = ("Federal Decree-Law No. 28 of 2022 on Tax Procedures and its amendments", "https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/Federal%20Decree-Law%20No.%2028%20of%202022%20and%20its%20amendments%20-%20for%20publishing%2012%202026.pdf")
NEXUS = ("Cabinet Decision No. 35 of 2025: nexus", "https://mof.gov.ae/wp-content/uploads/2025/04/Cabinet-Decision-No.-35-of-2025-on-Determination-of-a-Non-Resident-Persons-Nexus-in-the-State1.pdf")

PAGES = [
{
    "slug": "corporate-tax",
    "stage": 3,
    "hero": "downtown-dubai",
    "title": "Corporate Tax Consultant Dubai: Registration to Filing",
    "description": "UAE corporate tax help for mainland and free zone companies: rates, who must register, returns, free zone status, tax groups and deregistration.",
    "h1": "Corporate tax consultant in <em>Dubai</em>",
    "lede": "UAE corporate tax is 0% on the first AED 375,000 of taxable income and 9% above that. We prepare your registration, returns and closing papers for you to approve and file.",
    "blocks": [
        {"type": "table", "h2": "Which rate applies to you", "head": ["Taxpayer", "Rate"], "rows": [
            ["Company or individual in business", "0% on taxable income up to AED 375,000, then 9%"],
            ["Qualifying Free Zone Person", "0% on qualifying income, 9% on other taxable income"],
            ["Resident business electing Small Business Relief", "No corporate tax for the period. Revenue must be AED 3 million or less in this and every earlier tax period"],
            ["UAE entity of a multinational group with revenue of EUR 750 million or more in at least two of the last four years", "Top-up tax, to reach a 15% effective rate"],
        ], "note": "Artificially splitting one business to use the AED 375,000 band more than once can be treated as an arrangement to obtain a tax benefit."},
        {"type": "list", "h2": "Who is in scope", "items": [
            "<strong>UAE companies</strong>, mainland and free zone. Free zone companies register and file even when their income is taxed at 0%.",
            "<strong>Foreign companies</strong> managed and controlled in the UAE, or with a permanent establishment or a taxable nexus here. Income from UAE property creates a nexus.",
            "<strong>Individuals</strong> whose business turnover passes AED 1 million in a calendar year. Salary, private investment income and real estate investment income do not count.",
            "<strong>Exempt bodies</strong>, such as government entities and qualifying public benefit entities, follow separate rules.",
        ]},
        {"type": "table", "h2": "What we do, and the deadline behind it", "head": ["Service", "Deadline to work to"], "rows": [
            ["<a href=\"@/corporate-tax/registration/\">Preparing your corporate tax registration</a>", "3 months from incorporation for a new UAE company"],
            ["<a href=\"@/corporate-tax/filing/\">Preparing your corporate tax return</a>", "9 months from the end of the tax period, with payment"],
            ["Free zone status review", "Every tax period, before the return is filed"],
            ["Preparing a tax group application", "Before the end of the tax period in which the group should start"],
            ["<a href=\"@/corporate-tax/transfer-pricing/\">Transfer pricing</a>", "Disclosure with the return; files within 30 days of an FTA request"],
            ["Preparing a deregistration application", "3 months from the date the business ceases"],
        ]},
        {"type": "prose", "h2": "Free zone status and tax groups", "body": [
            "The free zone 0% rate has conditions. The company needs adequate substance in the UAE, qualifying income, audited financial statements and arm's length pricing. Its non-qualifying revenue must stay within 5% of total revenue or AED 5 million, whichever is lower. If it fails a condition, it loses the status for that tax period and the next four.",
            "<strong>Example.</strong> A free zone company has revenue of AED 20 million. Its limit is AED 1 million, because 5% of AED 20 million is lower than AED 5 million.",
            "A tax group files one return through the parent. The parent must hold at least 95% of the subsidiary's share capital and voting rights, and be entitled to 95% of its profits and net assets. Members need the same financial year and accounting standards. A Qualifying Free Zone Person cannot join.",
        ]},
        {"type": "steps", "h2": "Closing a company: deregistration", "items": [
            ("Collect the closing papers", "The FTA asks for the licence cancellation document and financial statements up to the cancellation date."),
            ("File and pay what is due", "The FTA will not deregister you until all returns are filed, including the final one, and all tax and penalties are paid."),
            ("Apply within three months", "A late application costs AED 1,000, then AED 1,000 a month, up to AED 10,000."),
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("How much is the corporate tax in the UAE?", "0% on taxable income up to AED 375,000 and 9% on the part above it. On taxable income of AED 1 million, the tax is AED 56,250."),
            ("What does a corporate tax consultant do?", "We check which rules apply, turn the accounting profit into taxable income, and prepare the registration and return for you to approve and file. If you want an outside adviser to represent you before the FTA, it must be a registered tax agent."),
            ("How much does corporate tax filing cost in Dubai?", "It depends on the state of your books, the number of transactions and whether you have related parties or free zone income. See <a href=\"@/pricing/\">pricing</a>."),
        ]},
    ],
    "sources": [TIMELINE, AUDIT, ("Ministerial Decision No. 73 of 2023: Small Business Relief", "https://mof.gov.ae/wp-content/uploads/2023/04/Ministerial-Decision-No.-73-of-2023-on-Small-Business-Relief-for-the-Purposes-of-Federal-Decree-Law-No.-47-of-2022.pdf"), LAW, RATES, FREE_ZONE, SBR, PENALTIES, SERVICE,
        ("Ministerial Decision No. 301 of 2024: tax groups", "https://mof.gov.ae/wp-content/uploads/2024/12/1-Ministerial-Decision-No.-301-of-2024-on-Tax-Group-for-the-Purposes-of-Federal-Decree-Law-No.-47-of-2022-on-the-Taxation-of-Corporations-and-Businesses-for-publishing.pdf"),
        ("FTA: Corporate Tax Deregistration service", "https://tax.gov.ae/en/services/corporate.tax.deregistration.aspx"),
        ("FTA Decision No. 6 of 2023: deregistration timeline", "https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/26%20april%20leg%20CT/FTA%20Decision%20No.%206%20of%202023%20on%20the%20Tax%20Deregistration%20Timeline%20-%20for%20publishing.pdf"),
        ("Ministry of Finance: Top-up Tax", "https://mof.gov.ae/en/public-finance/tax/top-up-tax/"),
        PROCEDURES, NEXUS],
    "related": ["corporate-tax/registration", "corporate-tax/filing", "corporate-tax/transfer-pricing"],
},
{
    "slug": "corporate-tax/registration",
    "stage": 0,
    "hero": "signing-desk",
    "title": "Corporate Tax Registration UAE: Deadlines and Documents",
    "description": "New UAE companies have 3 months to register for corporate tax. See deadlines, documents, EmaraTax steps, the AED 10,000 penalty and the waiver.",
    "h1": "Corporate tax <em>registration</em> in the UAE",
    "lede": "A company set up in the UAE today must apply for corporate tax registration within three months of incorporation. The FTA charges no fee, and a late application costs AED 10,000.",
    "blocks": [
        {"type": "table", "h2": "Your registration deadline", "head": ["Who you are", "Apply by"], "rows": [
            ["Company incorporated in the UAE on or after 1 March 2024, including free zones", "3 months from incorporation"],
            ["Foreign company effectively managed and controlled in the UAE", "3 months from the end of its financial year"],
            ["Company that became non-resident for UAE tax on or after 1 March 2024, with a permanent establishment in the UAE", "6 months from the date the establishment exists"],
            ["Non-resident company with a nexus, such as income from UAE property", "3 months from the date of the nexus"],
            ["Resident individual with business turnover above AED 1 million in a calendar year", "31 March of the next year"],
            ["Non-resident individual who passes the threshold", "3 months from becoming subject to tax"],
        ], "note": "Set by FTA Decision No. 3 of 2024, which the FTA still applies. UAE companies formed before 1 March 2024 had deadlines based on the month their licence was issued. All of those dates passed in 2024."},
        {"type": "callout", "title": "Two dates to check now", "body": "A company incorporated on 10 January 2027 must apply by 10 April 2027. A resident freelancer or sole owner who passed AED 1 million of business turnover during 2026 must apply by 31 March 2027."},
        {"type": "list", "h2": "Document checklist", "items": [
            "Trade licence, valid, including any branch licences",
            "Certificate of incorporation, memorandum of association or partnership agreement, if available",
            "Commercial registration certificate, or another official document from the licensing authority",
            "Emirates ID and passport of every owner holding more than 25%, and of each authorised signatory",
            "Proof that the signatory is authorised to act",
            "Every file as a PDF, up to 15 MB each",
        ]},
        {"type": "steps", "h2": "How to register on EmaraTax", "items": [
            ("Open the account", "Register for EmaraTax and activate the account. FTA services now need a UAE Pass login."),
            ("Create the taxable person", "Add a new Taxable Person Profile, then select View to open it."),
            ("Start the application", "Under Corporate Tax, open the Action menu and select Register."),
            ("Complete and submit", "We prepare the details and documents. You check them, upload the files and submit. The FTA estimates 25 minutes."),
            ("Wait for the number", "The FTA's target is 20 business days from a complete application. You then receive your Corporate Tax Registration Number."),
        ]},
        {"type": "prose", "h2": "Late registration: the AED 10,000 penalty and the waiver", "body": [
            "The FTA waives the late registration penalty if you file your first corporate tax return within seven months of the end of your first tax period. That is two months earlier than the normal filing deadline. If you already paid the penalty, the amount goes back to your tax account.",
            "<strong>Example.</strong> Your first tax period ends on 31 December 2026 and you registered late. File the return by 31 July 2027 and the penalty is waived. File in September 2027 and the return is on time, but the AED 10,000 stays.",
            "The waiver does not cover <a href=\"@/guides/corporate-tax-late-filing-penalty-uae/\">late filing penalties</a>.",
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("Is corporate tax registration free?", "Yes. The FTA lists the service as free of charge. Our fee is for preparing the application; see <a href=\"@/pricing/\">pricing</a>."),
            ("Do I register if I have no profit?", "Yes. The duty to register does not depend on profit. A small business must also register before it can claim Small Business Relief."),
            ("Does a UAE branch register separately?", "A UAE branch of a UAE company does not. It is part of the parent company, which registers and files for both."),
            ("Does every non-resident have to register?", "A non-resident that earns only UAE-sourced income and has no permanent establishment here is excepted. Check property income first, because it creates a nexus and a duty to register."),
            ("Is corporate tax registration the same as VAT registration?", "They are separate registrations with different tests. See <a href=\"@/vat-services/registration/\">VAT registration</a>."),
        ]},
    ],
    "sources": [TIMELINE, SERVICE,
        ("FTA: waiver of the late registration penalty", "https://tax.gov.ae/en/about.fta/waiver.of.penalties.aspx"),
        PENALTIES, LAW,
        ("Ministry of Finance: exception from registration", "https://mof.gov.ae/en/news/ministry-of-finance-issues-decision-on-exception-from-registration-for-corporate-tax-purposes/"),
        NEXUS],
    "related": ["filing", "corporate-tax", "pricing"],
},
{
    "slug": "corporate-tax/filing",
    "stage": 2,
    "hero": "dubai-skyline",
    "title": "Corporate Tax Filing UAE: Deadlines, Audit and Relief",
    "description": "File and pay UAE corporate tax within 9 months of year end. See deadlines, who needs audited accounts, Small Business Relief and a worked example.",
    "h1": "Corporate tax <em>filing</em> in the UAE",
    "lede": "File the return on EmaraTax and pay the tax within nine months of the end of your tax period. For the year ending 31 December 2026, that is 30 September 2027.",
    "blocks": [
        {"type": "table", "h2": "Filing and payment deadline by year end", "head": ["Tax period ends", "File and pay by"], "rows": [
            ["31 March 2026", "31 December 2026"],
            ["30 June 2026", "31 March 2027"],
            ["30 September 2026", "30 June 2027"],
            ["31 December 2026", "30 September 2027"],
            ["31 March 2027", "31 December 2027"],
        ], "note": "The return and the payment share one deadline. A loss or a zero tax bill does not remove the duty to file."},
        {"type": "list", "h2": "What to have ready for the return", "items": [
            "Financial statements. Attaching them is mandatory unless you elect for Small Business Relief",
            "Trial balance and general ledger that agree to those statements",
            "Adjustments: exempt income, disallowed costs and losses brought forward",
            "A list of transactions with related parties, owners and directors",
            "For free zone companies, revenue split into qualifying and non-qualifying",
            "Evidence for any foreign tax credit",
        ]},
        {"type": "table", "h2": "Do you need audited accounts?", "head": ["Taxpayer", "Audit required for corporate tax?"], "rows": [
            ["Revenue above AED 50 million in the tax period", "Yes"],
            ["Qualifying Free Zone Person, any revenue", "Yes"],
            ["Tax group, any revenue", "Yes, audited special purpose aggregated statements"],
            ["Everyone else", "Not under corporate tax rules"],
        ], "note": "Ministerial Decision No. 84 of 2025, for tax periods starting on or after 1 January 2025. A non-resident counts only revenue earned through its UAE establishment or nexus. A UAE entity's audit must be done by a UAE-registered auditor. For tax periods starting on or after 1 January 2026, a Qualifying Free Zone Person distributing goods in or from a Designated Zone also needs an agreed-upon procedures report, due within 30 days after the return deadline. We prepare the accounts and papers for the auditor."},
        {"type": "prose", "h2": "Worked example: from profit to tax", "body": [
            "A mainland trading company has revenue of AED 6 million and an accounting profit of AED 900,000. Its costs include AED 40,000 of client entertainment and AED 10,000 of government fines. It has a tax loss of AED 200,000 from the previous year.",
            "Add back half of the entertainment (AED 20,000) and all of the fines (AED 10,000). Taxable income before losses is AED 930,000. Losses can cover up to 75% of that figure, so the full AED 200,000 is usable. Taxable income is AED 730,000.",
            "The first AED 375,000 is taxed at 0%. The remaining AED 355,000 is taxed at 9%. <strong>Tax due: AED 31,950.</strong>",
        ]},
        {"type": "callout", "title": "Small Business Relief: elect in the return", "body": "A resident business with revenue of AED 3 million or less, in this and every earlier tax period, can elect to be treated as having no taxable income. The relief covers tax periods ending on or before 31 December 2029. Qualifying Free Zone Persons and members of multinational groups with revenue above AED 3.15 billion cannot use it. You must still register and file. The FTA says you cannot claim it later if you submit the return without the election."},
        {"type": "steps", "h2": "How we prepare your return", "items": [
            ("Close the books", "We reconcile bank, VAT returns and ledgers for the period. If records are behind, <a href=\"@/accounting-services/\">accounting</a> comes first."),
            ("Compute the tax", "We adjust the profit, test the reliefs and show you each step."),
            ("Review with you", "You check and approve the figures and the elections."),
            ("You file and pay", "You submit the approved return on EmaraTax and pay the FTA directly."),
            ("Keep the file", "The law requires records for seven years after the end of the tax period."),
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("What happens if I file late?", "AED 500 for each month or part of a month for the first 12 months, then AED 1,000 a month. Unpaid tax also carries 14% a year. See <a href=\"@/guides/corporate-tax-late-filing-penalty-uae/\">what a late return costs</a>."),
            ("Is an audit mandatory for all companies in the UAE?", "Not for corporate tax. The table above shows who needs one. Check your licensing authority's own rules as well."),
            ("What is the penalty for a wrong return?", "AED 500, unless you correct the return before the filing deadline. After that, a voluntary disclosure made before an audit notice also costs 1% a month on the tax difference. If you have not disclosed before the notice, a fixed 15% is added."),
        ]},
    ],
    "sources": [LAW, AUDIT, SBR,
        ("FTA Small Business Relief guide (published before the extension to 2029)", "https://tax.gov.ae/DataFolder/Files/Guides/CT/Small%20Business%20Relief%20Guide%20-%20EN%20-%2027%2008%202023.pdf"),
        RETURN_GUIDE, RATES, PENALTIES,
        ("FTA Decision No. 7 of 2025: tax group statements", "https://tax.gov.ae/Datafolder/Files/Legislation/2025/FTA-Decision-No-7-of-2025-for-publishing.pdf"),
        ("FTA Decision No. 6 of 2026: extra procedures for Designated Zone distributors", "https://tax.gov.ae/Datafolder/Files/Legislation/2026/FTA%20Decision%20No.%206%20of%202026%20on%20Determining%20the%20Additional%20Procedures%20for%20the%20Compliance%20of%20QFZP%20-%20for%20publishing%20-%2007%202026.pdf")],
    "related": ["registration", "transfer-pricing", "accounting-services"],
},
{
    "slug": "corporate-tax/transfer-pricing",
    "stage": 3,
    "hero": "dubai-waterfront",
    "title": "Transfer Pricing UAE: Disclosure, Master and Local File",
    "description": "UAE transfer pricing covers every related party deal. See the AED 40m and AED 500,000 disclosure tests, the AED 200m file threshold and a checklist.",
    "h1": "Transfer pricing in the <em>UAE</em>",
    "lede": "Deals with related parties must be priced as if the parties were independent, whatever the size of your business. The thresholds only decide how much you must disclose and document.",
    "blocks": [
        {"type": "table", "h2": "Which documents you need", "head": ["Document", "When it applies", "When it is due"], "rows": [
            ["Related party schedule", "All related party transactions total more than AED 40 million. Then disclose each category above AED 4 million. Any transaction with a downward adjustment must be disclosed whatever its value", "With the tax return"],
            ["Connected persons schedule", "Payments and benefits to an owner, director or officer, with their related parties, exceed AED 500,000", "With the tax return"],
            ["Master file and local file", "Your revenue is AED 200 million or more, or you belong to a multinational group with revenue of AED 3.15 billion or more", "Within 30 days of an FTA request"],
            ["Other support for your prices", "Any business the FTA asks", "Within 30 days of the request"],
        ], "note": "Dividends between related parties do not count towards the AED 40 million or AED 4 million tests. The FTA's guide says a UAE-headquartered group with no establishments abroad needs a local file but not a master file. A business that elects for Small Business Relief is outside the documentation rules for that period, but its prices must still be at arm's length."},
        {"type": "list", "h2": "Who counts as related or connected", "items": [
            "<strong>Related companies:</strong> one owns 50% or more of the other or controls it, or the same person owns 50% or more of both or controls both",
            "<strong>Related individuals:</strong> family up to the fourth degree, and a person with a company they control or own 50% or more of",
            "<strong>Connected persons:</strong> an individual owner, a director or an officer, and their related parties",
        ]},
        {"type": "prose", "h2": "Worked example: what gets disclosed", "body": [
            "A Dubai distributor buys goods for AED 38 million from its parent, pays AED 5 million in management fees to a sister company and AED 3 million in interest to the parent. The total is AED 46 million, so the related party schedule applies.",
            "Goods and services each exceed AED 4 million and go in the schedule. Interest, at AED 3 million, does not.",
            "The company also pays its owner-manager AED 720,000 a year. That is above AED 500,000, so the connected persons schedule applies too. The pay is deductible only up to market value for the work done, and only if it is wholly for the business.",
        ]},
        {"type": "callout", "title": "Two changes in 2026", "body": "<strong>December:</strong> FTA Directive No. 9 of 2026 says revenue and turnover from related party deals must meet the arm's length standard, for tax periods starting on or after 1 January 2026. In our reading, underpriced group sales can now affect tests based on revenue, such as the AED 3 million limit for Small Business Relief. <strong>July:</strong> the FTA confirmed that you do not need its approval before making a transfer pricing adjustment that lowers taxable income. You must disclose every transaction adjusted this way, whatever its value."},
        {"type": "list", "h2": "Transfer pricing checklist", "items": [
            "Ownership chart showing owners, directors and group companies",
            "List of related party and connected person transactions by type and value",
            "Signed agreements for goods, services, loans and royalties",
            "A short note of what each party does, owns and risks",
            "The pricing method used, normally one of the five in the law, and why it fits",
            "Benchmarking or other market evidence for the price",
            "Market evidence for owner and director pay",
            "Reconciliation of the schedules to the financial statements",
        ]},
        {"type": "steps", "h2": "How we help", "items": [
            ("Map", "We list the parties and transactions and test each threshold."),
            ("Price", "We help you choose the method and compare your terms with market evidence."),
            ("Document", "We prepare the schedules and, where required, the master and local files for you to approve. The FTA expects the documentation to exist by the time you submit the return."),
            ("Correct", "If a price is off, we calculate the adjustment for your <a href=\"@/corporate-tax/filing/\">tax return</a>."),
        ]},
        {"type": "faq", "h2": "Common questions", "items": [
            ("Is transfer pricing mandatory in the UAE?", "Yes. The arm's length rule applies to all related party transactions, domestic and cross-border, with no minimum value."),
            ("Do deals between two UAE companies go in the local file?", "Usually not, if both pay the same corporate tax rate. They do if the other party is exempt, has elected for Small Business Relief or is taxed at a different rate, such as a Qualifying Free Zone Person."),
            ("Does it matter for free zone companies?", "Yes. Arm's length pricing and transfer pricing documentation are conditions of the 0% rate. Failing one can cost the status for that period and the next four."),
            ("What are the penalties?", "A late disclosure costs AED 500 a month for 12 months, then AED 1,000 a month. Failing to keep required records costs AED 10,000, or AED 20,000 if repeated within 24 months. Any extra tax is on top."),
        ]},
    ],
    "sources": [LAW,
        ("Ministerial Decision No. 97 of 2023: master file and local file", "https://www.mof.gov.ae/wp-content/uploads/2023/05/Ministerial-Decision-No.-97-of-2023-for-the-Purposes-of-Federal-Decree-Law-No.-47-of-2022.pdf"),
        ("FTA Tax Returns guide (CTGTXR1, published before CTP011 removed the approval step for downward adjustments)", RETURN_GUIDE[1]),
        ("FTA Transfer Pricing guide (CTGTP1)", "https://tax.gov.ae/Datafolder/Files/Pdf/2023/Transfer%20Pricing%20Guide%20-%20EN%20-%2023%2010%202023.pdf"),
        DIRECTIVE, FREE_ZONE, PENALTIES,
        ("FTA Public Clarification CTP011: downward adjustments", "https://tax.gov.ae/Datafolder/Files/Pdf/2026/CTP011%20-%20TP%20downwards%20adjustment%20-07%202026.pdf")],
    "related": ["filing", "corporate-tax", "audit-support"],
},
]
