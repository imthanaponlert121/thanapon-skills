#!/usr/bin/env node
// token-guard: tracks context size and enforces a hard limit.
// Hook mode (UserPromptSubmit, PreToolUse): logs and blocks at the limit.
// Statusline mode (stdin has context_window, no hook_event_name): prints usage.
const fs = require('fs');
const path = require('path');

const LIMIT = parseInt(process.env.CLAUDE_TOKEN_LIMIT || '150000', 10);
const WARN_1 = 100000;
const WARN_2 = 130000;

const k = (n) => Math.round(n / 1000) + 'k';

function transcriptTokens(file) {
  if (!file || !fs.existsSync(file)) return null;
  const lines = fs.readFileSync(file, 'utf8').split('\n');
  for (let i = lines.length - 1; i >= 0; i--) {
    if (!lines[i].trim()) continue;
    let o;
    try { o = JSON.parse(lines[i]); } catch (e) { continue; }
    if (o.isSidechain) continue;
    const u = o.message && o.message.usage;
    if (u) {
      // Output tokens are included: they become input on the next request.
      return (u.input_tokens || 0) + (u.cache_creation_input_tokens || 0) +
        (u.cache_read_input_tokens || 0) + (u.output_tokens || 0);
    }
  }
  return null;
}

let raw = '';
process.stdin.on('data', (d) => (raw += d));
process.stdin.on('end', () => {
  let input;
  try { input = JSON.parse(raw || '{}'); } catch (e) { process.exit(0); }

  if (input.context_window && !input.hook_event_name) {
    const cu = input.context_window.current_usage;
    const used = cu
      ? (cu.input_tokens || 0) + (cu.cache_creation_input_tokens || 0) + (cu.cache_read_input_tokens || 0)
      : 0;
    console.log('ctx ' + k(used) + '/' + k(LIMIT) + ' (' + Math.round((used / LIMIT) * 100) + '%)');
    process.exit(0);
  }

  const event = input.hook_event_name;
  const tokens = transcriptTokens(input.transcript_path);
  if (tokens === null) process.exit(0);

  if (event === 'UserPromptSubmit') {
    try {
      const dir = path.join(process.env.CLAUDE_PROJECT_DIR || input.cwd || process.cwd(), '.claude');
      fs.mkdirSync(dir, { recursive: true });
      fs.appendFileSync(
        path.join(dir, 'token-log.jsonl'),
        JSON.stringify({ ts: new Date().toISOString(), session_id: input.session_id, tokens, limit: LIMIT }) + '\n'
      );
    } catch (e) { /* logging must never break the session */ }

    const prompt = (input.prompt || '').trim();
    const isEscape = /^\/(compact|clear)(\s|$)/.test(prompt);
    if (tokens >= LIMIT && !isEscape) {
      console.error('Token limit reached: context is ' + k(tokens) + ' of ' + k(LIMIT) + '. Run /compact or /clear to continue.');
      process.exit(2);
    }
    if (tokens >= WARN_1) {
      const level = tokens >= WARN_2 ? 'High' : 'Notice';
      console.log(JSON.stringify({
        systemMessage: level + ': context is ' + k(tokens) + ' of ' + k(LIMIT) + '. Consider /compact soon.',
      }));
    }
  } else if (event === 'PreToolUse' && tokens >= LIMIT) {
    console.error('Token limit reached: context is ' + k(tokens) + ' of ' + k(LIMIT) + '. Stop and ask the user to run /compact or /clear.');
    process.exit(2);
  }
  process.exit(0);
});
