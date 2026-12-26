# retail-orders: a daily job, a SQL pipeline, a dashboard and an alert

A small online shop's orders. Every morning a job lands yesterday's files, one run per country, refreshes the tables, updates the dashboard and settles refunds. The inspector finds no problems here.

## What to look at

Open `databricks.yml` and click **Open Graph** (the cube and magnifier button at the top right of the editor).

- **Bundle overview.** Jobs, the pipeline, the dashboard and the alert on the left, and what they use on the right. Click a box to light up what it is linked to.
- **The daily job.** Click **Open** on `daily_orders`. It has a loop (`land_orders`), an if/else condition with a true and a false branch (`any_orders`), a pipeline, a SQL file, another job, a dashboard, and a last task that runs whatever happened before it.
- **The pipeline's tables.** Click **Data flow** on `orders`. `exchange_rates` is dashed, because the job loads it outside the pipeline.
- **A target.** Pick `prod` in the first dropdown to see its own schedule, catalog and lowest order value. This one needs a Databricks sign-in.
- **Copy review.** On the job, it copies a summary for a chat, or a full report with a picture for a pull request.

## See what a branch changes

The branch `example/week-of-work` is a week of work on this bundle: a new country, a new task, an earlier schedule, a renamed volume, a different alert. Seeing it needs a version of the inspector newer than 0.14.0.

```sh
git switch example/week-of-work
```

Then open the **Changes** row under `retail-orders` in the inspector's sidebar. Look for:

- the alert `low_sales`, which the next deploy may delete
- the job's tasks: one new and four changed, one of those only in its notebook's code
- the schedule, which changes in `dev` only, as `prod` has its own
- `min_order_value`, which changes in `prod` only
- the pipeline, whose YAML is the same while one of its SQL files isn't
- **Copy changes**: a short summary of what is in view, or a full report with a graph of the changed tasks

The same report in a terminal: `npx @uncoverthestack/databricks-bundle-inspector changes retail-orders`.

To go back: `git switch main`.

## Run it

It deploys to a workspace with serverless compute, a catalog called `workspace` and a SQL warehouse called `Serverless Starter Warehouse`. Both names are variables in `databricks.yml`. It makes its own sample orders.

```sh
databricks bundle deploy -t dev
databricks secrets put-secret retail-orders-dev api_key --string-value demo
databricks bundle run daily_orders -t dev
databricks bundle destroy -t dev
```
