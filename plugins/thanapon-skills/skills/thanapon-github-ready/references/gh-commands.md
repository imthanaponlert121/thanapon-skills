# gh commands

Show each command with the real `owner/repo` filled in. Run only on the user's yes. Needs `gh auth status` to pass; if not, hand the commands over as text.

| Goal | Command | Limits |
|------|---------|--------|
| Description and topics | `gh repo edit --description "..." --add-topic a --add-topic b` | needs write access |
| Features | `gh repo edit --enable-issues --enable-discussions=false --delete-branch-on-merge` | |
| Vulnerability alerts | `gh api -X PUT repos/OWNER/REPO/vulnerability-alerts` | admin |
| Branch protection | `gh api -X PUT repos/OWNER/REPO/branches/BRANCH/protection --input protection.json` | admin; the CI check name must have run once |
| Release | `gh release create vX.Y.Z --title "vX.Y.Z" --notes-file notes.md` | tag must exist or be created; publishes publicly |
| CI status | `gh run list --limit 3` | read only |

Branch protection body (write to a scratch file, not the repo):

```json
{
  "required_status_checks": {"strict": true, "contexts": ["CI_JOB_NAME"]},
  "enforce_admins": false,
  "required_pull_request_reviews": {"required_approving_review_count": 0},
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
```

A solo maintainer cannot approve their own PR, so keep the required approvals at 0 unless the user has collaborators.
