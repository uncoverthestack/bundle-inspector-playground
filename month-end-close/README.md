# month-end-close: 12 mistakes that `bundle validate` accepts

A finance team's month-end close: load invoices, refresh the ledger, reconcile three entities, post the journals, send a report. `databricks bundle validate` says `Validation OK!`. It has 12 mistakes in it, of the kind that slip through a review.

## Find them

- **10 problems and 1 note** are in the Problems panel. Point at an underlined line to see what is wrong and how to fix it. For the whole picture, open the graph and click **Issues**.
- **1 more** is on the pipeline's **Data flow** page. Look for a dashed box that shouldn't be there.

Version 0.14.0 of the inspector finds 5 of the 12. The rest need a newer version.

Try it before you read on.

<details>
<summary><b>The 12 mistakes, and what each one does</b></summary>

![The month_end_close job with its issues listed: each one says what is wrong and how to fix it](../images/month-end.png)

**The deploy fails**

| Where | Mistake | What happens |
|---|---|---|
| `month_end_close.job.yml`, `send_report` | Reads a value from `load_invoice`. The task is `load_invoices` | "Task 'load_invoice' does not exist." The schema, volume, alert, pipeline and other job are already created by then |

**The run fails**

| Where | Mistake | What happens |
|---|---|---|
| `load_invoices.py` | Imports `lib.accounts`, and `.gitignore` has `lib/` | The file isn't uploaded, so the import fails |
| `month_end_close.job.yml`, `refresh_ledger` | The job runs a pipeline that is `continuous` | In `prod`: "Pipeline update already in progress". Development mode turns `continuous` off, so `dev` works |
| `ledger_by_entity.sql` | Reads `ledger_entires`. The table is `ledger_entries` | The update fails: no such table. This is the one on the Data flow page |
| `month_end_close.job.yml`, `reconcile` | One of the loop's items says `acount` | Only that one fails, and the run says "Some iterations failed" |
| `month_end_close.job.yml`, `all_matched` | Compares a value that every round of the loop sets | The value is a list, and a condition can't compare one |
| `open_items.sql` | Quotes around `{{opened_before}}` | Databricks adds quotes of its own, so the SQL is broken |
| `finance.yml`, `open_items` | The alert checks `open_invoices`. Its query returns `open_items` | The alert ends in an error instead of warning anyone |

**Nothing fails, and the result is wrong**

| Where | Mistake | What happens |
|---|---|---|
| `month_end_close.job.yml`, `load_invoices` | `{{job.start_time - 1.day.iso_date}}` has no parentheses | The notebook gets that text instead of a date |
| `year_to_date.sql` | Reads `${fiscal_year}`, which the pipeline doesn't set | It becomes empty text, so the table has no rows |
| `month_end_close.job.yml`, `send_report` | Waits for both the true and the false branch | Only one of them runs, so the report is never sent |
| `month_end_close.job.yml`, `post_journals` | Passes `approver`. The other job reads `approved_by` | The journals say they were approved by `nobody` |

</details>

## Accept a warning

`resources/archive/close_2025.job.yml` isn't deployed on purpose. The inspector would warn about that, so its first line says `# dabi-ignore` and why. It is still counted: open `month-end-close` in the sidebar, and its **Problems** row says `1 ignored`.

To do the same for another warning, put the cursor on it, open the light bulb and choose **Ignore warnings on this line**.

## Fix them all

With all 12 fixed, this bundle deploys and runs. We did that on a real workspace. Two fixes need more than a corrected word:

- **The condition on a list:** add a task after the loop that adds the values up and sets one number, and compare that.
- **The report that never goes out:** let it wait for `post_journals` and `list_open_items`, with `run_if: AT_LEAST_ONE_SUCCESS`.
