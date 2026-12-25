# 08: pipeline glob with no files

The pipeline's sources are `transformation/**`. The SQL files are in `transformations/`. Validate and deploy pass, and the pipeline's update fails: `LIBRARY_FILE_NOT_FOUND`.

**The inspector says:** `missing_pipeline_source` on the glob.

**Fix:** change the glob to `../transformations/**`.
