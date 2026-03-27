# Changelog

## [2.0.0] - 2026-03-27

### Added
- **Urgency tier system**: Subscriptions now classified into 🔴 Urgent (≤7 days), 🟠 Soon (8–30 days), 🟡 Upcoming (31–90 days), ⚪ Later (91–365 days)
- **Days Until Renewal** column with human-readable relative time
- Urgency banner in dashboard header when renewals are imminent
- Sectioned table layout grouped by urgency tier
- Muted styling for "Later This Year" items to reduce visual noise
- Renewal date projection up to 12 months out for annual subscriptions

### Changed
- Default sort is now urgency-first, then by nearest renewal date
- Spreadsheet export now includes urgency tier column with color-coded rows
- Dashboard filter tabs changed from status-based to urgency-based (This Week / This Month / 3+ Months)

## [1.0.0] - 2026-03-27

### Added
- Initial release
- Gmail search with 7 query patterns for subscription email discovery
- False positive filtering (newsletters, marketing, job alerts)
- Snippet + body dual parsing for Razorpay and Stripe emails
- Invoice attachment detection
- One-time purchase classification
- Interactive React dashboard with search, sort, and filter
- Formatted .xlsx spreadsheet export with color-coded status rows
- Reference file with 50+ common subscription sender domains
