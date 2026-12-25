# loyalty-app: an app on Lakebase, with branches

Shop staff look up a member and add points. The app keeps its data in a Lakebase (Postgres) project. There is no job and no pipeline in this bundle. The inspector finds no problems here.

## What to look at

Open `databricks.yml` and click **Open Graph**. The line from the app goes to the Lakebase project, whose box says how many branches it has. Click **Branches** on it:

- **production**: made with the project. It has the app's database, the synced member list and a daily snapshot.
- **staging**: a copy of production that stays.
- **points_expiry**: made from staging for one feature. It expires after 7 days. The page also says the bundle sets no endpoint for it, so it keeps the one Databricks makes.

![The branches page: production, staging made from it, and points_expiry made from staging](../images/branches.png)

Select a branch for its details and a link to the lines that define it.

## Run it

It deploys to a workspace with Databricks Apps, Lakebase and a catalog called `workspace`. The app and the database cost money while they are up, so remove them when you are done.

```sh
databricks bundle deploy -t dev
databricks bundle run loyalty_desk -t dev
databricks bundle destroy -t dev
```
