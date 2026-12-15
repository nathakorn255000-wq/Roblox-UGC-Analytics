# Data sources and verification

Source: **Roblox Creator Analytics**, four screenshots submitted directly by the operator, visually checked on 15 December 2026 (the submission date, not the verified data end date).

| Source image | Section | Verified fields |
|---|---|---|
| image(7).webp | Avatar items / Top Avatar Items | 121,479 Robux; -17.3%; 6,874 units; -16.4%; Miku 3,176 units and 56,894 Robux; selector and date text |
| image(8).webp | Top Avatar Items table | All 10 rows, units sold, revenue, sales growth, revenue growth, creation dates; pagination 1–10 of 48 |
| image(9).webp | Communities / Visitor Traffic | 2,249 visits (-26.7%), 975 unique users (-26.0%) |
| image(10).webp | Miku analytics / Country | Miku 56,894 Robux (-35.1%) and 3,176 sales (-34.9%); ten country percentages |

Every provided numerical value agrees with the corresponding visible screenshot. The screenshot uses the full title "Don Quixote in the name of Love and Hate", preserved in CSV. The table is sorted by descending revenue. The supplied name "Tokai Teio Hair" is retained as shown. Korea appears as "Korea"; ISO3 KOR is a mapping convention, not a claim about unreported geographic data.

## Data lineage
- business_overview.csv: images 7, 8 and 9.
- product_sales.csv: image 8, Miku independently corroborated by images 7 and 10.
- country_distribution.csv: image 10. ISO codes are visualization metadata, not business measurements.
- Computed residuals and percentages: analysis.py; not independently reported figures.

No original pixels were altered to extract daily values. Original attachments remain available to the user in Library. Private links are in assets/original_screenshots/README.md; local image bytes could not be materialized.

## Date ambiguity
The first screenshot says "Last 90 days" and "Data from 11/6/2026 to 12/14/2026"; the x-axis visibly spans Sep through Dec 14. We preserve the strings without choosing a date interpretation or asserting a confirmed 90-day period. Verify through an authorized official CSV export or screenshots with consistent dates and comparison definition. No access credentials are requested.

