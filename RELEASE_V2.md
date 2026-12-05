# V2.0 release candidate

This candidate adds the approved 13-day Power BI Foundation course under `course-v2/`. The V1 application and its generators remain at the repository root.

## Review workflow

The release branch starts from `development`. Its pull request targets `development`. Pull requests targeting `development` and pushes to `development` build a runtime-only preview artifact named `learning-hub-preview`. Both jobs in the production Pages workflow require `refs/heads/main`. Production release requires separate approval.

## Local validation

Use Python with `course-v2/requirements.txt` and Node.js. Run `python course-v2/tools/build_site.py --output site-preview` with a new or empty output directory. Serve that directory over HTTP to test the student experience. The same command with a separate output directory and `--production` stages the production text locally.

The staging directory contains the student HTML, CSS, JavaScript and generated student content. Quiz feedback and sample interview responses are available in the browser. The formal assessment answer key is excluded.

## Progress and resources

The V2 app reads the two V1 completion keys and displays the prior topic count. Each V2 day has independent completion tracking under `alh-full-course-preview-v1`. Both published V1 topic links open Day 1. Four embedded CSV files are downloadable without signing in.

## Review before release

Review the preview artifact, browser and accessibility results in the release pull request. The labs simulate Power BI interactions. Live Power BI, PBIX assessment and classroom timings require separate verification.
