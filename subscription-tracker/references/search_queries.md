# Common Subscription Email Patterns

Reference for identifying subscription-related emails from popular services. Use this to improve extraction accuracy.

## High-Confidence Sender Domains

These domains almost always indicate subscription/billing emails:

| Category | Domains |
|---|---|
| Streaming | netflix.com, spotify.com, disneyplus.com, hulu.com, hbomax.com, primevideo.com, apple.com, youtube.com |
| Productivity | adobe.com, microsoft.com, google.com (Google One/Workspace), notion.so, slack.com, dropbox.com, zoom.us, canva.com |
| Cloud/Dev | amazonaws.com, cloud.google.com, azure.microsoft.com, digitalocean.com, heroku.com, vercel.com, netlify.com, github.com |
| Fintech/Payments | paypal.com, stripe.com, razorpay.com, paytm.com |
| News/Content | nytimes.com, wsj.com, medium.com, substack.com, economist.com |
| Fitness/Health | strava.com, headspace.com, calm.com, peloton.com, fitbit.com |
| AI/Tools | openai.com, anthropic.com, midjourney.com, grammarly.com, jasper.ai, cursor.com |
| Storage | icloud.com, onedrive.com, box.com, mega.nz |
| VPN/Security | nordvpn.com, expressvpn.com, 1password.com, lastpass.com, dashlane.com |
| India-specific | hotstar.com, jiocinema.com, gaana.com, wynk.in, zomato.com, swiggy.in |

## Subject Line Patterns

High-signal keywords that appear in subscription email subjects:

- `receipt`, `invoice`, `payment confirmation`, `payment received`
- `subscription`, `renewal`, `renewing`, `renewed`
- `billing statement`, `your bill`, `amount due`
- `trial ending`, `trial expires`, `trial period`
- `auto-renewal`, `auto-renew`, `will be charged`
- `membership`, `plan`, `upgrade`, `downgrade`
- `cancellation`, `cancel`, `cancelled`
- `thanks for your payment`, `thank you for your purchase`

## Amount Extraction Patterns

Look for currency amounts near these keywords:
- `Total:`, `Amount:`, `Charged:`, `Price:`, `Subtotal:`
- `Amount due:`, `You paid:`, `Payment of`
- Currency symbols: `$`, `₹`, `€`, `£`, `¥`
- Patterns: `$XX.XX`, `₹XXX`, `USD XX.XX`

## Date Extraction Patterns

Look for dates near these phrases:
- `Renews on`, `Next billing date`, `Due date`
- `Will be charged on`, `Payment date`, `Billing date`
- `Expires on`, `Valid until`, `Cancel before`
- `Trial ends`, `Free until`

Date formats to handle:
- `March 15, 2025`, `15 Mar 2025`, `2025-03-15`
- `03/15/2025`, `15/03/2025`
- `15th March`, `March 15th`

## Billing Cycle Detection

| Keyword | Cycle |
|---|---|
| monthly, per month, /mo, /month | monthly |
| annually, per year, /yr, yearly, annual | annual |
| quarterly, per quarter, every 3 months | quarterly |
| weekly, per week, /wk | weekly |
| one-time, lifetime, forever | one-time |
