#!/usr/bin/env bash
# token-guard: tracks context size and enforces a hard limit. Requires jq.
# Hook mode (UserPromptSubmit, PreToolUse): logs and blocks at the limit.
# Statusline mode (stdin has context_window, no hook_event_name): prints usage.
set -u

LIMIT="${CLAUDE_TOKEN_LIMIT:-400000}"
WARN_1=$(( LIMIT * 2 / 3 ))
WARN_2=$(( LIMIT * 13 / 15 ))

if ! command -v jq >/dev/null 2>&1; then
  echo "token-guard: jq is required but not installed" >&2
  exit 1
fi

input="$(cat)"
k() { echo "$(( ($1 + 500) / 1000 ))k"; }

event="$(echo "$input" | jq -r '.hook_event_name // empty' 2>/dev/null)"

if [ -z "$event" ] && echo "$input" | jq -e '.context_window' >/dev/null 2>&1; then
  used="$(echo "$input" | jq -r '(.context_window.current_usage // {}) | (.input_tokens // 0) + (.cache_creation_input_tokens // 0) + (.cache_read_input_tokens // 0)')"
  echo "ctx $(k "$used")/$(k "$LIMIT") ($(( used * 100 / LIMIT ))%)"
  exit 0
fi

tp="$(echo "$input" | jq -r '.transcript_path // empty')"
[ -n "$tp" ] && [ -f "$tp" ] || exit 0

# Output tokens are included: they become input on the next request.
tokens="$(jq -rs '[.[] | select(.isSidechain != true) | select((.message.usage? // null) != null)] | last | if . then (.message.usage | (.input_tokens // 0) + (.cache_creation_input_tokens // 0) + (.cache_read_input_tokens // 0) + (.output_tokens // 0)) else empty end' "$tp" 2>/dev/null || true)"
[ -n "$tokens" ] || exit 0

if [ "$event" = "UserPromptSubmit" ]; then
  dir="${CLAUDE_PROJECT_DIR:-$(echo "$input" | jq -r '.cwd // "."')}/.claude"
  mkdir -p "$dir" 2>/dev/null && \
    jq -cn --arg ts "$(date -u +%Y-%m-%dT%H:%M:%SZ)" --arg sid "$(echo "$input" | jq -r '.session_id // ""')" \
      --argjson t "$tokens" --argjson l "$LIMIT" '{ts:$ts,session_id:$sid,tokens:$t,limit:$l}' \
      >> "$dir/token-log.jsonl" 2>/dev/null

  prompt="$(echo "$input" | jq -r '.prompt // ""' | sed -e 's/^[[:space:]]*//')"
  case "$prompt" in
    /compact|/compact\ *|/clear|/clear\ *) escape=1 ;;
    *) escape=0 ;;
  esac
  if [ "$tokens" -ge "$LIMIT" ] && [ "$escape" -eq 0 ]; then
    echo "Token limit reached: context is $(k "$tokens") of $(k "$LIMIT"). Run /compact or /clear to continue." >&2
    exit 2
  fi
  if [ "$tokens" -ge "$WARN_1" ]; then
    level="Notice"; [ "$tokens" -ge "$WARN_2" ] && level="High"
    jq -cn --arg m "$level: context is $(k "$tokens") of $(k "$LIMIT"). Consider /compact soon." '{systemMessage:$m}'
  fi
elif [ "$event" = "PreToolUse" ] && [ "$tokens" -ge "$LIMIT" ]; then
  echo "Token limit reached: context is $(k "$tokens") of $(k "$LIMIT"). Stop and ask the user to run /compact or /clear." >&2
  exit 2
fi
exit 0
