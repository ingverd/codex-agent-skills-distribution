# Updating the collection

Keep the development workspace and the distribution as separate Git repositories. Never merge its history, push its branches, mirror it, or copy its whole working tree into this repository.

## Review and import

From a clean checkout of this distribution:

```sh
# Pin the reviewed source commit so dry-run and apply use identical inputs.
SOURCE_SHA=$(git -C /path/to/source-checkout rev-parse HEAD)

# Inspect exactly which approved files differ; does not write.
python3 tools/refresh.py /path/to/source-checkout --ref "$SOURCE_SHA"

# Build a reviewable diff in this checkout; no commit or push.
python3 tools/refresh.py /path/to/source-checkout --ref "$SOURCE_SHA" --apply

git diff --stat
git diff
```

The importer reads **committed** UTF-8 files at the given revision, only from `tools/allowlist.txt`. It never copies `.git`, untracked files, hidden configuration, binary assets, new paths, or arbitrary new skill directories. It rejects missing entries, non-regular files, and common private-data/secret indicators before writing. It does not claim that a pattern scan proves safety. Add locally relevant identifiers to its check with repeated `--deny "literal"` options. Do not commit the identifiers or put sensitive values in retained shell history or logs. New files require an explicit review and allowlist change.

Some distribution content is maintained separately: the README, notices/licenses, and the generalized batch-delivery skill. Review upstream changes to these deliberately; they are not blindly overwritten by the importer. Review any upstream license changes and preserve notices.

Before committing:
1. Inspect the complete diff, including example data, URLs, paths and references. Check new material for secrets, personal details, internal project facts and redistribution rights.
2. Run `git diff --check` and relevant skill validation. Keep unrelated changes out of the commit.
3. Commit reviewed changes using a GitHub-provided noreply address for both author and committer. Verify the commit metadata before pushing. Use a repository-local Git config or per-command settings, not a global override.
4. Push an ordinary reviewed commit or PR to this distribution only. If in doubt, keep the repository private. Never push a source branch or history.

The importer does not make changes to the source repository, remove existing files, publish a branch, or change visibility. An automatic scheduled *review* could be added separately, but publishing remains a deliberate action.
