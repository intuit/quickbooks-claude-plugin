# A decision

Read this before the first read or question for a decision,
however it was picked from the /advisory menu.

Ask what is being decided, its size and timing, in one message, unless the accountant said them.

Read what the decision touches: `reports_profit_and_loss` by month for the last twelve months,
`reports_balance_sheet` as of today, and receivables and payables aging.

- **A hire:** monthly cost (salary plus the employer's share the accountant gives, or "salary
  only"), against average monthly net income and cash. With payroll tools, current payroll cost
  from `qbo_payroll_get_payslips`.
- **A loan:** `qbo_lending_estimate_loan_payments` with `loan_amount`, `annual_interest_rate`
  and `repayment_period_months` (ask for any the accountant has not given); its
  `estimate.monthlyPayment` against average monthly net income. Existing loans from
  `qbo_lending_get_loans`.
- **A price change:** revenue at the new price on last year's volume, labelled as a scenario.
- **A new location or big purchase:** the cost against cash and monthly net income.

Show the scenario in a small table (today, with the decision) and say what the books can and
cannot tell. Every scenario is labelled as one; the choice is the client's.
