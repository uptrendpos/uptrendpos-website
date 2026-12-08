# RECORD: Errors found while auditing the tenant screenshots (8 Dec 2026)

Source: `Documentation_ScreenShots.zip` (356 screenshots, Windows app v1.3.1 build 14, demo01 Grocery Wholesale on Enterprise + demo289 Pharmacy). Numbers like #183 are the screenshot numbers in the zip.
Purpose: list for Hamza to fix, and the accounting points for Abdul to re-test on the demo shop. Nothing here was changed in the app.

## A. Accounting (re-test on demo first)

Checked and correct: P&L (#182) sales 5,10,750, COGS 4,79,000, gross profit 31,750, net profit 49,749. Balance Sheet (#184) is balanced. Trial balance MainCash 4,48,750 and Meezan 1,00,000 match the bank screens. Inventory 11,000 matches Stock Value. PO-0001 = GRN-0001 = PI-0001 = 4,90,000. Cash flow in 5,61,500, out 12,750. Installment schedule 69,667 + 69,667 + 69,666 = 2,09,000.

| # | What is wrong | Proof (screenshots) | Standard fix |
|---|---|---|---|
| A1 | **Customer overpayment goes into negative receivables.** Mr Ali's only bill INV-000006 was Rs 45,000 (20,000 paid, 25,000 udhaar), but a payment of Rs 45,000 was accepted (BRV-0003). He has now paid Rs 65,000. AR control is -20,000 while customer balances show 0 (the internal books check flags it). The Balance Sheet shows Accounts Receivable Rs -20,000 and the dashboard shows Receivables -Rs 20,001 and AR turnover -25.5x. | #145, #142, #184, #225, books check #224, CRM #100 (Mr Ali "0 bills") | Block a receipt above the pending amount, or post the extra to 2008 Customer Advances and show it on the customer as an advance. Also link INV-000006 to Mr Ali in CRM. |
| A2 | **Installment markup loses Rs 1.** Plan: 1,90,000 x 10% = 19,000, total 2,09,000. Posted receivable is 2,08,999 and earned markup is 18,999 (3 x 6,333). Trial balance shows 1006 Installments Receivable Rs 1 Cr, and the Balance Sheet shows Rs -1. The schedule print shows "Markup Rs 18,998.67", while the create screen shows +Rs 19,000. | #10, #13, #20, #139, #183, #184 | Keep the markup at 19,000 and put the rounding rupee on the last installment (6,334). Show no paisa on printed rupee amounts. |
| A3 | **Exchange counted twice in sales reports.** INV-000001 was re-posted to Rs 1,050 and credit note CN-0001 (Rs 11,750) is subtracted again. The Daily Sales Summary shows net 3,09,000, the Owner Overview shows "Rs 3.09 lac after returns" and the Sales Dashboard shows Total sales 3.09 lac. Revenue per customer of Rs 61,800 uses the same wrong base. The books (CRV-0001 12,800 less CPV-0001 11,750) give POS sales of 3,20,750. | #89, #155, #194, #204 | For an exchange that already rewrote the invoice, the reports must not subtract the credit note again (or keep the invoice at 12,800 and subtract the CN once, as the GL does). |
| A4 | **Installment sale missing from the stock movement reports.** Daily Stock shows "Opening -120, Sold 480", and an opening stock can never be negative: the 100 SunFlower oil sold on installment are missing. Running Cost shows opening -100, -10 and -10. Batch & Expiry still shows full lots for SunFlower (100) and Kisan (100), and Products shows "1 lot" on items with 0 stock. | #173, #175, #134, #31 | Installment sales and exchange lines must write stock movements and reduce lot quantities like a POS sale. |
| A5 | **Return totals disagree.** Income & Transactions shows "Total Returned Rs 0 - 0 returns" while CN-0001 exists and the Sales Dashboard shows a 3.7% return rate. | #139, #89 | Use one returns source. |
| A6 | **EBITDA lower than net profit.** EBITDA (approx.) is Rs 30,750 but net profit is Rs 49,749, because markup income is left out of EBITDA. | #225 | Include markup (other operating income), or rename the tile. |
| A7 | The Electricity expense posts to 5000 General Expenses although the chart has 5003 Utilities Expense. | #182, #227 | Map expense categories to their expense heads. |
| A8 | The Profit Dashboard daily trend shows a loss point of about -Rs 1,24,70x on a day that had only profitable sales. | #189 | Check the chart's data series. |
| A9 | Installment sales (Rs 1,90,000) are in GL sales and in Income & Transactions, but not in the Sales Dashboard, Top products, ABC analysis, Item-wise or Daily Sales Summary (all show 3,20,750). | #89-#92, #110, #155-#158 | Decide one rule and label it ("POS sales only"), or include them. |
| A10 | MainCash shows available Rs 4,49,750 in the purchase screen (#127) but Rs 4,48,750 on the Urdu POS later (#338). The Rs 1,000 electricity expense probably explains it. Confirm only. | #127, #338 | n/a |
| A11 | The Cash Counter shift has been open since 12:01 with "Opening 0, Cash In 0, Cash Out 0" although every sale went into MainCash. | #143 | Count session sales in the shift, or explain the label. |

## B. Data and logic

| # | What is wrong | Proof |
|---|---|---|
| B1 | **Time shown +8 hours on some screens.** CN-0001 shows 08:38 PM and Income & Transactions shows the sales at 08:01-08:13 PM, while Cash & Bank and the Sales Dashboard show 12:01-12:13 PM (the photos were taken around 12:40 PM). The time is converted twice. | #86, #140, #146 |
| B2 | Batch setting contradicts itself. Product Settings says "Batch number OFF - hidden and not asked anywhere", but Product Fields shows Batch No ON, the POS searches "by batch" and quick keys show "Batch: 8765". | #117, #119, #270 |
| B3 | Sync screen: "1 change(s) were not saved - POS settings (discount limits, number format) - This login is not allowed to change it" on the owner/admin login. The Audit Trail logs the same change 4 times. | #327, #328, #297 |
| B4 | Backup on this PC: "Last copy 1 h ago" but "Copies kept 0". | #327 |
| B5 | The plan badge changes on the same login and day: "Custom plan" (old name) on Home and Profile, "Enterprise plan" elsewhere. | #28, #60, #313 |
| B6 | The Pay/upgrade toggle reads "Monthly" while the prices show "/ year" (12,000 / 24,000 / 60,000). The website says the first year has 10% off (10,800 / 21,600 / 54,000). One of the two is wrong. Plan names read "Basic/ Starter" and "Pro/Business". | #62-#68 |
| B7 | Register: phone OTP text says "6-letter code" with placeholder ABCDEF, the email screen uses 123456, and the real sign-in code email has 8 digits. | #349, #351, #352 |
| B8 | Audit Trail: an entry tagged **DELETE - sales** reads "Created user demo01@... (admin)" and has an Undo button. | #300 |
| B9 | Tax & Digital Invoices: every bill has an active "Send to FBR" button while Digital Invoicing says NO TOKEN. | #296 |
| B10 | Two discount limits disagree: Branch "Discount Limit (empty = no limit, manager PIN)" vs Prices & Discounts "Discount Limits (default 50%)" plus per-login limits. Which one wins is not clear. | #248, #291 |
| B11 | Customer phones saved as "0312534535" (10 digits) and "023493284" (9 digits). The phone validation lets invalid numbers through (standing validation rule). | #100 |
| B12 | Sales History header has a red delete icon. Confirm that it cannot delete a posted sale. | #78-#81 |

## C. Wrong text for the business type / internal words shown to customers

| # | What is wrong | Proof |
|---|---|---|
| C1 | **New grocery shop prints our brand and pharmacy terms by default.** Bill Design defaults: shop name "UpTrendPos", phone 0319 2223292, footer "N/S Spray, Syp & Drops are not returnable". These appear on the installment print and on receipts. | #255, #256, #20 |
| C2 | **White-label conflict.** Document Styles says Enterprise includes white-label and has "Remove Powered by UpTrendPos", but the "Developed by UpTrend Pos, 03192223292" line is locked "Always on" on every A4/A5 bill. | #249, #259, #267 |
| C3 | Pharmacy examples in a grocery shop: "e.g. Panadol 500mg Tablet", "injection, syrup, diaper, inhaler", "e.g. Molfix 2", and sample receipt items Panadol, Surf Excel, Dettol. | #37, #40, #52, #263 |
| C4 | Three fields are all labelled "Type" (Bakery, Sugar/Salt, Sauces) on Add Product and Size & Color. Add the category to each label. | #38, #52 |
| C5 | Grocery shop: "Kitchen Printing - Upgrade to unlock" in the menu (it is food-only, not a plan lock). Owner-only list shows "Tables" and "Kitchen Printing". | #249, #283 |
| C6 | Internal codes in customer text: "Override price (from P7)" and "Send Queue (S86)". | #285, #310 |
| C7 | The Design gallery (Appearance) is a developer check screen with SD-02 codes and fake numbers. Hide it from shops. | #317-#325 |
| C8 | Brand spelling on one print: "UpTrendPos", "UpTrendPOS", "UpTrend Pos". | #20, #21, #267 |
| C9 | Number format mixed: the shop uses Lac/crore, but Bank Accounts shows "Rs 549K", and lists show "Rs.50000", "Rs.1050/unit" and "Rs 50,000" side by side. | #29, #83, #144 |
| C10 | Urdu UI leaves some labels in English: Welcome, Forgot Password, Log In, the hero line, "Discount in % - limit 50%", "Name A-Z", "LOTS", "Net Quantity (e.g. 950)", "N/A", "Piece". | #346, #347, #338-#341 |
| C11 | "Walk through" (should be "Walk-in") on Sale Confirmed. Delete account shows "Confirm your password" and "Password" stacked. Customer-wise Sales header reads "CreditLast bill". "Demo - Installments" shows the ordinary udhaar as "Outstanding Balance" above the plan. | #6, #344, #160, #13 |
| C12 | Layout: the active sidebar item is wrong on My Profile (Products is highlighted). The last menu group label "Customers & Udhaar" is clipped behind the Delete account/Logout block. The login/register floating photo card overlaps the headline. | #60, #28, #357 |
| C13 | Catalog data: names start with item codes and have typos ("0009 Lahori Mixture", "004 Miusical Soft Bear", "0059 Pasta Penne 250 GMS"). | #55 |
| C14 | Register Enterprise "Includes" list shows Attendance & Payroll + Payroll (Salaries) + Payroll (Advanced): 3 payroll lines. | #355, #356 |

## D. Privacy (screenshots only, not app bugs)
These screenshots must never be used publicly: #62-#66 (personal bank accounts, IBAN, JazzCash number), #349 (real phone number), #352 (Gmail inbox), #353 (personal email), #48 (WhatsApp notification with a phone number). The website guide uses none of them. Brand and product names in the screenshots it does use were replaced with generic names.
