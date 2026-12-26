# Bundle Inspector Playground

Databricks bundles to try [Databricks Bundle Inspector](https://marketplace.visualstudio.com/items?itemName=UncoverTheStack.databricks-bundle-inspector) on. Some are complete projects to explore. Others pass `databricks bundle validate` and then break when you deploy or run them.

No Databricks account is needed. The inspector checks a bundle inside your editor, without signing in.

![The Bundle Changes tab on retail-orders: a new alert, one that may be deleted, and nine changes in the daily job](images/bundle-changes.png)

## Try it in your browser

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/uncoverthestack/bundle-inspector-playground)

This opens VS Code in your browser with the Databricks CLI and the inspector already installed. It needs a GitHub account and uses a little of your free Codespaces time.

## Try it on your machine

1. Install the [Databricks CLI](https://docs.databricks.com/dev-tools/cli/install.html) and the [Bundle Inspector](https://marketplace.visualstudio.com/items?itemName=UncoverTheStack.databricks-bundle-inspector) extension. In Cursor or Windsurf, get it from [Open VSX](https://open-vsx.org/extension/UncoverTheStack/databricks-bundle-inspector).
2. Clone this repo and open the whole folder in VS Code.
3. Click the inspector's icon in the Activity Bar (a cube with a magnifier). It lists every bundle here with its result.

The inspector checks the first 10 bundles of a folder by itself, and this repo has 14. Click **Check All Databricks Bundles Again**, at the top of the list, to check the rest.

## Start here: four realistic bundles

| Bundle | What it is | What it shows |
|---|---|---|
| [retail-orders](retail-orders) | A shop's daily orders: two jobs, a SQL pipeline, a dashboard and an alert | The bundle overview, a job graph with a loop and an if/else, two targets, and **what a branch changes** before you deploy it |
| [web-clickstream](web-clickstream) | Website events: a pipeline in Python and SQL, and a small model | A pipeline's tables and what feeds them, read from its **Python** code |
| [loyalty-app](loyalty-app) | An app with a Lakebase (Postgres) database | A bundle with no jobs, and its **database branches** |
| [month-end-close](month-end-close) | A finance team's month-end, with **12 mistakes** that `bundle validate` accepts | Problems at their exact line, how to fix each one, and how to accept a warning |

Some of this is newer than version 0.14.0 of the inspector: what a branch changes (also in a terminal), data flow from Python, accepting a warning, and 7 of the 12 mistakes. With 0.14.0 you won't see those yet.

## See what a branch changes

Three example branches, each with changes to one bundle. They are only there to look at, and are never merged.

| Branch | Bundle | What you see |
|---|---|---|
| [`example/week-of-work`](https://github.com/uncoverthestack/bundle-inspector-playground/compare/main...example/week-of-work) | [retail-orders](retail-orders#see-what-a-branch-changes) | 13 changes: an alert that the next deploy may delete, a new task, changed notebooks, and changes only `dev` or only `prod` has |
| [`example/move-catalog`](https://github.com/uncoverthestack/bundle-inspector-playground/compare/main...example/move-catalog) | [web-clickstream](web-clickstream#see-what-a-branch-changes) | One edited variable, after which the next deploy may delete and recreate a schema and a volume |
| [`example/points-expire`](https://github.com/uncoverthestack/bundle-inspector-playground/compare/main...example/points-expire) | [loyalty-app](loyalty-app#see-what-a-branch-changes) | A database branch that the next deploy may delete, and new code in an app |

1. Switch to a branch, with `git switch example/week-of-work` or by clicking the branch name at the bottom left of VS Code.
2. In the inspector's sidebar, open the **Changes** row under the bundle. It compares your files with where the branch left `main`.
3. Click **Copy changes** at the top right. **Short summary** copies what is in view, for a chat. **Full report** copies the whole bundle with a graph of the changed tasks, for a pull request.

`git switch main` takes you back. The links in the table show the same change on GitHub, as lines of YAML and code.

The full report also comes from a terminal, on the branch you are on:

```sh
npx @uncoverthestack/databricks-bundle-inspector changes retail-orders
```

## One mistake each

Nine small bundles with a single mistake. Open the Problems panel (`Ctrl+Shift+M`, or `Cmd+Shift+M` on a Mac), fix the mistake, save, and its warning goes away.

| Folder | The mistake | `bundle validate` | What actually happens |
|---|---|---|---|
| [01-include-typo](one-mistake-each/01-include-typo) | `include` says `resource/` instead of `resources/` | OK | A whole job is silently left out of the deploy |
| [02-gitignored-file](one-mistake-each/02-gitignored-file) | A task runs a file that `.gitignore` skips | OK | The file is never uploaded. The run fails: "Cannot read the python file" |
| [03-unknown-dependency](one-mistake-each/03-unknown-dependency) | `depends_on` names `laod` instead of `load` | OK | Deploy fails: "Invalid dependency graph" |
| [04-dependency-loop](one-mistake-each/04-dependency-loop) | Two tasks wait on each other | OK | Deploy fails: "circular dependencies are not allowed" |
| [05-duplicate-task-key](one-mistake-each/05-duplicate-task-key) | Two tasks share one `task_key` | OK | They are merged into one task, so one notebook never runs |
| [06-widget-not-passed](one-mistake-each/06-widget-not-passed) | The notebook reads widget `schema`, the task passes `schema_name` | OK | The run fails when the notebook reads the widget |
| [07-task-value-not-set](one-mistake-each/07-task-value-not-set) | A task reads task value `rowcount`, the upstream task sets `row_count` | OK | The run fails on the missing key |
| [08-pipeline-missing-source](one-mistake-each/08-pipeline-missing-source) | A pipeline's glob points at `transformation/`, the folder is `transformations/` | OK | The pipeline's update fails: `LIBRARY_FILE_NOT_FOUND` |
| [09-secret-scope-key](one-mistake-each/09-secret-scope-key) | Code reads secret scope `api_keys`, the bundle's key, not its name | OK | The run fails: "Secret does not exist with scope: api_keys" |

## Break one yourself

[clean](clean) is a small correct bundle. [BREAK_IT.md](BREAK_IT.md) lists edits to make in it, and what the inspector should say for each.

## In a terminal

The same checks run without an editor. This needs the Databricks CLI and Node.js 22 or newer:

```sh
npx @uncoverthestack/databricks-bundle-inspector check
```

It ends with exit code `1` when it finds errors, so a pull request can fail before anything is deployed. [More about the command-line tool](https://github.com/uncoverthestack/databricks-bundle-inspector/blob/main/cli/README.md).

## It missed something?

If you broke a bundle and the inspector said nothing, or it warned about something that works, [open an issue](../../issues/new?template=missed-catch.yml). Say what you changed and which Databricks CLI version you have (`databricks --version`). Those reports are the most useful feedback the project gets.

## How these were checked

With Databricks CLI v1.33.0, on 25 December 2026:

- **Every bundle, and every edit in [BREAK_IT.md](BREAK_IT.md)**, went through `databricks bundle validate -t dev` and through the inspector.
- **retail-orders, web-clickstream and loyalty-app** were deployed to a real workspace with serverless compute, and their jobs and app were run. Their `prod` targets were only validated.
- **month-end-close** was deployed as it is, which fails on the misspelled task. A copy with all 12 mistakes fixed was deployed and ran. What the other 11 do comes from smaller bundles with the same mistake, run on a real workspace. Most are in the inspector's [list of tested mistakes](https://github.com/uncoverthestack/databricks-bundle-inspector/blob/main/docs/tested-rules.md).
- **The three example branches** were made on 26 December. They went through `databricks bundle validate` without signing in, and through the inspector, which finds no problems in them. They were not deployed. `example/move-catalog` needs a catalog called `analytics`.
- **The nine small bundles:** 02, 08 and 09 were deployed and run that day, and 03 to 07 with an earlier CLI version. 01 was seen in the CLI's output, which lists one job, not two.

## Telemetry

The extension shows a notice before it sends any usage data. See [what it collects](https://github.com/uncoverthestack/databricks-bundle-inspector/blob/main/docs/telemetry.md) and how to turn it off.
