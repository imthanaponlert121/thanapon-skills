# token-guard: tracks context size and enforces a hard limit.
# Hook mode (UserPromptSubmit, PreToolUse): logs and blocks at the limit.
# Statusline mode (stdin has context_window, no hook_event_name): prints usage.
$limit = 400000
if ($env:CLAUDE_TOKEN_LIMIT) { $limit = [int]$env:CLAUDE_TOKEN_LIMIT }
$warn1 = [int]($limit * 2 / 3)
$warn2 = [int]($limit * 13 / 15)

function K($n) { return ([math]::Round($n / 1000)).ToString() + 'k' }

$raw = [Console]::In.ReadToEnd()
try { $in = $raw | ConvertFrom-Json } catch { exit 0 }

if ($in.context_window -and -not $in.hook_event_name) {
    $cu = $in.context_window.current_usage
    $used = 0
    if ($cu) { $used = [int]$cu.input_tokens + [int]$cu.cache_creation_input_tokens + [int]$cu.cache_read_input_tokens }
    Write-Output ("ctx " + (K $used) + "/" + (K $limit) + " (" + [math]::Round($used * 100 / $limit) + "%)")
    exit 0
}

$event = $in.hook_event_name
$tokens = $null
if ($in.transcript_path -and (Test-Path -LiteralPath $in.transcript_path)) {
    $lines = Get-Content -LiteralPath $in.transcript_path
    for ($i = $lines.Count - 1; $i -ge 0; $i--) {
        if (-not $lines[$i].Trim()) { continue }
        try { $o = $lines[$i] | ConvertFrom-Json } catch { continue }
        if ($o.isSidechain) { continue }
        $u = $o.message.usage
        if ($u) {
            # Output tokens are included: they become input on the next request.
            $tokens = [int]$u.input_tokens + [int]$u.cache_creation_input_tokens + [int]$u.cache_read_input_tokens + [int]$u.output_tokens
            break
        }
    }
}
if ($null -eq $tokens) { exit 0 }

if ($event -eq 'UserPromptSubmit') {
    try {
        $base = $env:CLAUDE_PROJECT_DIR
        if (-not $base) { $base = $in.cwd }
        if (-not $base) { $base = (Get-Location).Path }
        $dir = Join-Path $base '.claude'
        New-Item -ItemType Directory -Force -Path $dir | Out-Null
        $entry = @{ ts = (Get-Date).ToUniversalTime().ToString('o'); session_id = $in.session_id; tokens = $tokens; limit = $limit } | ConvertTo-Json -Compress
        Add-Content -LiteralPath (Join-Path $dir 'token-log.jsonl') -Value $entry
    } catch { }

    $prompt = ([string]$in.prompt).Trim()
    $isEscape = $prompt -match '^/(compact|clear)(\s|$)'
    if ($tokens -ge $limit -and -not $isEscape) {
        [Console]::Error.WriteLine("Token limit reached: context is $(K $tokens) of $(K $limit). Run /compact or /clear to continue.")
        exit 2
    }
    if ($tokens -ge $warn1) {
        $level = 'Notice'
        if ($tokens -ge $warn2) { $level = 'High' }
        @{ systemMessage = "${level}: context is $(K $tokens) of $(K $limit). Consider /compact soon." } | ConvertTo-Json -Compress
    }
}
elseif ($event -eq 'PreToolUse' -and $tokens -ge $limit) {
    [Console]::Error.WriteLine("Token limit reached: context is $(K $tokens) of $(K $limit). Stop and ask the user to run /compact or /clear.")
    exit 2
}
exit 0
