# The AbacusAI Bot research pattern

Notes from reading the unpacked agent bundle of AbacusAI Bot (`@earendil-works/pi` fork,
build `650c82d`, 2026-11-23). The point of writing it down: the quality comes from the
harness, not the model, so the pattern is portable. Note that AbacusAI Bot's own bundled
`web-research/SKILL.md` is only ~54 lines (covering source ranking, dates, cross-checking,
and reporting gaps), while the four mechanisms below live in code (`session-*.js`) — trying
to simulate all of that code-level enforcement inside a massive skill prompt backfires.

Their own comment in `config-*.js` says it plainly:

> each provider's cheap, fast driver, because the harness carries quality here rather
> than the model tier … DeepSeek V4 Flash leads because the guardrails were tuned and
> measured against it.

**Caveat (added 2026-11-27): that sentence is true about cost, not accuracy.** Holding
the model fixed, harness choice moves tokens-per-solved-task by up to 40× but pass rate
by only 0–8 pp — comparable to the 4–10 pp a model upgrade buys. Anthropic's own
analysis names model choice as one of three factors in BrowseComp variance, and reports
that a model upgrade beat doubling the token budget. So: the harness carries *efficiency*;
capability still buys accuracy, and no published study isolates cheap-model-plus-tuned-
harness on a research task.

Four mechanisms do almost all of the work.

## 1. Search results are read from citation data, never from prose

The search tool does not hand the model a blob of text to paraphrase. It extracts
answers from structured citation blocks only — `web_search_tool_result`, `url_citation`,
`groundingChunks` — and the code says so explicitly:

> results are read ONLY from structured citation data … never from the model's prose.

The search call is also a fixed, boring prompt with a hard budget:

```
Search the web for: ${query}

Use your web search tool. Then answer in two or three sentences, citing what you found.
```

with `max_uses` defaulting to 5, and a separate env override
(`ABACUSAI_BOT_SEARCH_MODEL`) so the search backend is a different, cheaper model than
the writer.

**Why it works:** the model never gets to invent a URL, because URLs arrive as data. And
with two or three sentences per query, a search cannot quietly become a summary
generation.

## 2. A cost ladder: search → fetch → browser, cheapest first

Three tiers with very different costs, and the expensive one is fenced off:

| Tier | Role | Guardrail |
| --- | --- | --- |
| `web_search` | Find pages. Leads only. | `max_uses` 5 per call |
| fetch | Read one page as text | Cheap, the default next step |
| `browser_task` | Drive a real browser | 720 s budget, 3 runs per dispatch window, **`report_fields` required**, documented as "NOT the way to read the web" |

`browser_task` is a sub-agent with a fixed return shape, so a browsing run must declare
up front which fields it will come back with. A run that returns without them is
visibly incomplete rather than vaguely disappointing.

**Why it works:** the model's lazy path (re-search) and its expensive path (browse) are
both bounded, so the middle path — actually reading the source — is the one that costs
least.

## 3. Sub-agents return conclusions, not transcripts

`delegate_task` spawns a worker with a 900 s timeout, no nesting, one folder of scope,
and it returns **only the final answer** — no reasoning trace, no browsing history, no
intermediate pages. It also runs without a permission gate, which is a deliberate
trade: the guardrail is scope, not prompts to the user.

**Why it works:** the parent's context stays clean. Nothing widens the main
conversation except the conclusion and its sources, so a long research task doesn't
degrade into a growing pile of half-read pages.

## 4. A fixed prompt prefix, cached

The system prompt is assembled from stable blocks in a stable order — base prompt,
`PRODUCT_FACTS_PROMPT`, `DELIVERABLE_QUALITY_PROMPT`, `ASKED_FOR_PROMPT`, then task
context — with a compaction anchor that survives history compaction. Stability is the
point: an unchanged prefix is a cache hit, and a cache hit is a cheaper, more
consistent agent.

`DELIVERABLE_QUALITY_PROMPT` sets the default effort explicitly: a plain research
request gets "about 3 or 4 searches and a few pages read, then write", and any fact must
be sourced or labelled sample data.

**Why it works:** effort is decided by the harness, not negotiated per turn, so the
model neither skimps nor spirals.

## The shape to copy

1. **Make sources data, not prose.** Your search tool should return
   `{ url, title, quote, published }` objects that the writer can only cite verbatim.
   Reject output that cites anything else.
2. **Bound each tier.** A per-call result cap on search, a field-requirement on any
   browser run, a timeout on every sub-agent.
3. **Make the middle tier cheapest.** If re-searching is cheaper than fetching, you get
   snippets. Price the tiers so reading the page wins.
4. **Return conclusions upward.** Sub-agents hand back an answer plus its sources;
   synthesis and judgement stay in one place.
5. **Freeze the prefix.** Same blocks, same order, every turn, so caching works and
   effort is a constant rather than a mood.
6. **Give the writer a "no source" exit.** A report must be allowed to say "not
   established" — otherwise the tidy answer is always the cheaper one.

The honest caveat: the model still writes the sentences, so this buys you fewer
fabricated sources and better-bounded effort, not flawless reasoning. What it removes
is the failure mode where a confident paragraph is built on a URL that does not exist.
