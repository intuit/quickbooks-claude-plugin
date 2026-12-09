# Where the money is made

Read this before the first read or question for where the money is made,
however it was picked from the /advisory menu.

For the period (ask when not named):

- **Service lines:** `reports_profit_and_loss` with `summarize_by: "Class"`. Use the class split
  only when the classes carry most of the income. With no class, or most income under Not
  Specified (classes that tag only costs), use `reports_run` `ItemSales` instead: revenue by
  product or service, with its gross margin where it reports cost. Say which was used and why.
- **Customers:** `reports_run` `ProfitAndLossByCust`. Per customer: one with costs tagged to it
  shows revenue, costs and net from its column, and says that net leaves out costs under Not
  Specified, so it is not the customer's full profit; one whose column has no costs shows revenue
  and share only, and says its costs are not tagged. Say "costs are not tagged by customer" only
  when no customer has any. The largest customer's share of sales, when the report is whole.

Show a table per view: revenue, costs, margin (or share of revenue). Then two or three lines:
the strongest and weakest line, what drives the gap where the figures show it, and concentration
risk when one customer is over a quarter of sales.
