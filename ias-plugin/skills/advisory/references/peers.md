# Peers

Read this before the first read or question for how it compares with similar businesses,
however it was picked from the /advisory menu.

Compare the client with similar businesses from two sources, side by side, each labelled. Never
blend them into one figure.

## Comparable periods

- Percentages (gross margin, net margin, expense shares) compare across period lengths: a margin
  for ten months compares with a full-year benchmark.
- Amounts (revenue, profit, expenses) need a full year. When the review period is not one, also
  run `reports_profit_and_loss` for the trailing twelve months ending the last complete month, and
  use that for amount comparisons, labelled as such.

## QuickBooks peers

When `benchmarking_quickbooks_account` is listed, call it with the client's `realm_id` for
`profit`, `revenue` and `expenses`, yearly. Its figures are "QuickBooks peers (regional and
national)".

- It covers its own `benchmarkPeriodRange`, not the review period: name that range. When the
  client's `metricValue` is 0 but the books show activity outside that range, say the window does
  not cover the client's books; never report "100% behind".
- A regional or national average of 0 or empty means no peer data for that metric: "not
  available", not a comparison.
- Never divide one peer average by another (profit by revenue) to get a peer margin: they come
  from different samples.
- `company_profile_required`: skip it. Saving an industry is a write this skill never makes. The
  peers table says QuickBooks peer figures need the client's industry and state on its profile.
- Not listed: the peers table says "QuickBooks peer benchmark is not available on this
  connection".
- Failed twice: the peers table says it did not answer.

## Public benchmarks

When web search is available, two or three searches for the client's industry (from
`company_get_info`, or what the accountant calls the business): typical gross margin, net
margin, payroll or cost-of-sales share, and revenue per employee or per client when published.

- Keep each figure with its source link, year and region. Prefer industry associations, government
  statistics and published surveys over vendor blogs.
- A range: give the range and where the client falls in it.

## Verdict

For each comparable metric: ahead, in line or behind, with both figures and the source. Only a
metric with no comparable figure says "no comparable benchmark", with the reason.
