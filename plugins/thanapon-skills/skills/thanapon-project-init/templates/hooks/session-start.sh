#!/usr/bin/env bash
# session-start: reports git status and points to the relevant docs.
set -u
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

branch=""
changed=""
if git rev-parse --git-dir >/dev/null 2>&1; then
  branch="$(git branch --show-current 2>/dev/null || true)"
  [ -n "$branch" ] && echo "branch: $branch"
  last="$(git log -1 --pretty='%h %s' 2>/dev/null || true)"
  [ -n "$last" ] && echo "last commit: $last"
  changed="$(git diff --name-only HEAD~1 2>/dev/null || true)"
fi

suggest() { # pattern, doc
  if echo "$changed" | grep -Eiq "$1" && [ -f "docs/$2" ]; then echo "suggested doc: docs/$2"; fi
}
suggest 'test|spec' guides/TESTING.md
suggest 'dockerfile|k8s|deploy' guides/DEPLOYMENT.md
suggest 'api|routes' guides/API.md
suggest 'prisma|migrations|schema' guides/DATABASE.md
if echo "$changed" | grep -Eiq 'prisma|migrations'; then
  echo "warning: database changes detected, review migrations before deploying"
fi

if [ -f .env.production ]; then
  echo "environment: production config present. Changes need PR review"
elif [ -f .env.staging ]; then
  echo "environment: staging config present. Test migrations on staging first, back up before deletes"
else
  echo "environment: development"
fi
if [ -f docs/plan/roadmap.md ]; then echo "status and next step: docs/plan/roadmap.md (read only if needed)"; fi
exit 0
