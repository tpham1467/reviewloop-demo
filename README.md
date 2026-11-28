# reviewloop demo

A small shop module that [reviewloop](https://github.com/tpham1467/reviewloop) reviews in GitHub Actions.

Open the pull requests to see real runs: inline findings on the exact lines, suggested changes, the summary
comment, and a `/reviewloop recheck` that resolves the fixed threads.

The workflow in `.github/workflows/reviewloop.yml` installs reviewloop from source at a pinned commit, because no
release is published yet. After the first release it becomes `uses: tpham1467/reviewloop@v0`.
