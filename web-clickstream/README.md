# web-clickstream: a pipeline written in Python

Page views and purchases from a website and an app come in. Visits, a table per market and campaign results come out, and a small model learns who buys. The inspector finds no problems here.

## What to look at

Open `databricks.yml`, click **Open Graph**, then **Data flow** on the `clickstream` pipeline. The page is read from the Python and SQL files, without running them. Reading Python needs a version of the inspector newer than 0.14.0.

![The Data flow page: files on the left, then the tables and views they feed, step by step](../images/data-flow.png)

- **`page_views_raw`, `page_views_clean`, `visits`**: Python tables, each with a link to its line. `visits` uses a function from `src/shared/visits.py`, and the page follows it there.
- **`purchases`**: one table filled by two flows, from the website and from the app.
- **`visits_{market}`**: made in a loop, one table for each market in the pipeline's configuration. The names are only known when it runs, so the page shows the code and says so.
- **`campaign_results`**: from a SQL file in the same pipeline.
- **`campaigns`**: dashed, because another job loads it.

Then go back to the overview and select the pipeline: **Configuration** and **Alerts** open to their values. The `refresh_clickstream` job starts when a file arrives, and its box says so.

## See what a branch changes

The branch `example/move-catalog` moves this bundle to another catalog. Seeing it needs a version of the inspector newer than 0.14.0.

```sh
git switch example/move-catalog
```

Then open the **Changes** row under `web-clickstream` in the inspector's sidebar.

![The Bundle Changes tab on web-clickstream: the edited variable catalog, and the schema and volume that the next deploy may delete and recreate](../images/move-catalog.png)

Look for:

- the variable `catalog`: one edited line, after which the next deploy may delete and recreate the schema `web` and the volume `events`. It is one warning with both names
- **dev only** beside it, as `prod` has its own catalog
- `scikit-learn`, which gets a newer version
- `campaign_results.sql`, marked on the pipeline, whose folder it is in
- `src/shared/visits.py`, at the end under **Not compared**: it changed too, but no setting names it, as the pipeline's code imports it

To go back: `git switch main`.

## Run it

It deploys to a workspace with serverless compute and a catalog called `workspace`.

```sh
databricks bundle deploy -t dev
databricks bundle run sample_events -t dev
databricks bundle run refresh_clickstream -t dev
databricks bundle destroy -t dev
```
