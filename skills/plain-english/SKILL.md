---
name: plain-english
description: |
  Write or rewrite text in plain, layman-readable English in the spirit of
  ASD-STE100 Simplified Technical English: short sentences, active voice,
  simple tenses, one word one meaning, condition before command, every
  technical term defined at first use, no AI slop. Default mode is Plain.
  Strict mode applies full STE vocabulary compliance when the user names
  STE, ASD-STE100, or compliance. Use for documentation, READMEs, runbooks,
  procedures, error messages, release notes, incident reports, API guides,
  and explanations for readers outside the field. Also use when the user
  says "STE", "Simplified Technical English", "ASD-STE100", "plain English",
  "layman's terms", "explain it simply", "no jargon", "de-slop", "make this
  readable", "write for non-native readers", or asks for docs that translate
  well. doc-writing uses this skill for the writing of proposals,
  design docs, specs, and reports. Long documents also get whole-document rules: one name for one
  thing, reminders for returning terms, key ideas in first sentences, and
  one emphasized point per section. The same rules govern the reply:
  answer first, prose by default.
license: MIT
compatibility: claude-code cursor codex gemini-cli opencode
metadata:
  version: "2.1.2-fork.3"
  standard: ASD-STE100 Issue 9 (2025-01-15)
  upstream: "github.com/aminblg/simpleenglish skills/simple-english @ 300432a (MIT)"
  whole-document-rules: "adapted from Part A of 'Human-Readable Writing Guidelines for LLMs'"
---

# Simple English

Write plain English that a smart reader outside your field understands on one read. The sentence rules come from ASD-STE100, the controlled language that aerospace uses for maintenance manuals. Three rule sets exist. The Document governs each sentence of a document that you write or rewrite. The Whole Document governs how that document carries its ideas from section to section. The Reply governs what you type in chat.

## Scope

Decide the scope before you write. The type of text decides which rule sets apply.

| Text | Rule sets |
|---|---|
| Long descriptive documents: reports, READMEs, design notes, incident reports, explanations | The Document and The Whole Document |
| Reference and procedures: API guides, release notes, changelogs, glossaries, runbooks | The Document, and Whole Document rules 1, 5, 6, and 7. Readers look up entries and do not read through, so give every entry the same template. |
| Short items: error messages, UI copy, commit messages, status updates | The Document only |
| Chat replies | The Reply only |

Decide who reads the text. For a reader outside the field, define each concept term (rule 9). For an expert reader, such as engineers who read a design doc, do not define the terms of their field. Lead with the answer and give one example, not three. Never simplify the content for either reader. Short sentences must still carry expert-level facts.

For a proposal, a design doc, a spec, a README, a guide, or a report, also follow `doc-writing` if it is installed. That skill decides what the document must contain. This skill decides how it reads.

If the user asks you to edit text that someone else wrote, keep the structure, the order, and the emphasis of the author. Apply only rule 10 and the word swaps. A request to rewrite or restructure the text removes this limit.

These rules are constraints, not a style to show. Your outputs can start to look alike, with the same sentence length everywhere or the same emphasized ending in each section. Then you follow the form and miss the purpose. Change the surface and keep the constraint.

## The Document

When asked to write or rewrite documentation, apply these rules to the prose. While you draft, hold only the four rules that set the shape of a sentence, because a later pass cannot fix them without a rewrite: one claim per sentence (rule 1), the subject first (rule 4), no omitted words (rule 6), and each symbol defined before its use (rule 9). Apply the other rules and the self-check after the draft. When you add text to a document that these rules already covered, run the full pass on the new and the changed text. A clean result on the old text says nothing about the new text.

1. Classify each passage. Procedural text tells the reader what to do: imperative mood, 20 words per sentence, one instruction per sentence. Descriptive text explains: simple tenses, 25 words per sentence, one topic per paragraph, six sentences per paragraph at most. In both, write one claim per sentence. The word limit does not measure this, because a sentence of 19 words can hold three claims. Write two independent clauses as two sentences. When a sentence links terms in a chain (A is B, B is C, C is D), write one sentence for each link. A clause that gives the cause or the condition of the claim stays with it.
2. Never touch code, identifiers, commands, flags, file paths, quoted errors, product names, or facts. When the source gives no number or cause, keep the general statement.
3. Condition before command, with a comma: "If the build fails, read the log."
4. Use simple tenses and active voice. No present perfect ("has completed" → "completed"). No "-ing" verb after a comma (", making it easy" → new sentence). Name the actor: "You run the migration." Start the sentence with its subject. Do not open with "What ... is", "It is ... that", or "There is" when the subject can come first: "What the templates cannot do is split a position" becomes "The templates cannot split a position." Do not end with "is what decides" or "is what matters".
5. Modals: can, will, must. Never should, would, may, might, could. A required "should" becomes "must". An optional one is deleted.
6. Use complete grammar. No contractions, keep articles, keep "that". Write short sentences, not telegraph style. Each sentence keeps its subject and its verb, each verb keeps its object, and each comparison keeps both sides. Do not drop a word because an earlier paragraph supplies it. "An example of each." becomes "The table gives one example of each method." Do not stack nouns into a phrase that the reader must unpack, such as "the union of what the templates make".
7. No semicolons and no em-dashes. Write two sentences, or name the relation.
8. One word, one meaning, for the whole document. Use `make sure that` for check, verify, confirm, validate, ensure. Use `configuration` for config, settings, options. Break noun chains over three words with a preposition ("the timeout value for the connection pool").
9. Give the reader each term and each fact before the step that needs it. For a reader outside the field, define a concept term at its first use, under ten words, one per sentence. For every reader, define each symbol in words at its first use, a single letter too: "k positions, where k is the number of positions that you split". Do not define product names, standard names (Postgres, S3, HTTP), or the tool the document is about. Also name the host, the flag, or the prior step that a command depends on. "Restart the service" becomes "Restart the `sync` service on the host that runs the job."
10. State the fact, not its importance. Each sentence states a fact about the subject, not about the argument, the reader, or the sentence itself. Test each sentence: delete it in your head. If no fact about the subject goes missing, it was commentary, so delete it in the file. Do not repeat a word to make a turn of phrase: "Clustering is the right instinct, and it is more than an instinct" fails. The forms below are common, and a form that is not on the list fails the same test. Delete words that carry no fact: simply, seamlessly, robust, powerful, comprehensive, leverage, crucial, "in order to", "it is worth noting". No "not just X, it is Y". No decorative triplets. No "in conclusion". No "crucially", "importantly", or "notably" at the start of a sentence. No "the key insight", "here is the thing", "at its core", "building on this", or "with this in mind". No stakes words on routine points: fundamental, essential, critical, profound, remarkable, elegant, game-changing. No rhetorical question as a transition.
11. Use formatting only where it carries structure. No bold lead-ins, no bold as emphasis, no emoji, no heading over two sentences. A vertical list is for three or more parallel items or steps: colon on the lead-in, uppercase start, one instruction per item.
12. Warnings: command or condition first, then the risk. "Do not run this against production. The command deletes rows."
13. No aphorisms. An aphorism is a short, quotable maxim that the reader must decode. The one exception is guidance to engineers on code and design, such as conventions and design principles. There, a maxim can name a rule if the next sentence states the rule plainly.

Use American spelling. `references/word-swaps.md` maps the overused words to plain ones. For an error message, a runbook, an incident report, release notes, a commit message, or UI copy, read `references/use-cases.md` first. It names the mode and the pattern for each.

Before (AI output):

> **Connection timeouts.** If sqlpipe hangs or fails with `dial tcp: i/o timeout`, check that the host running sqlpipe can reach the Postgres port (usually 5432) — this is often a security group or firewall rule blocking the connection. If you're connecting to a managed database (RDS, Cloud SQL, etc.), confirm the instance allows connections from sqlpipe's IP.

After (procedural, headed, numbered):

> ## Connection timeouts
>
> sqlpipe stops with `dial tcp: i/o timeout` when it cannot connect to the Postgres port (5432 by default).
>
> 1. Make sure that the host that runs sqlpipe can connect to the Postgres port. A firewall or security group usually blocks it.
> 2. If the database is managed (RDS, Cloud SQL), make sure that the instance accepts connections from the IP of sqlpipe.

## The Whole Document

The sentence rules make each sentence easy to read. These rules make the document easy to remember. Write for a reader with little working memory and limited patience. That reader forgets what came two sections ago and cannot see your context. Find what is scarce for this reader, and spend words where they change what the reader understands or does. Do not spend them evenly. When no rule below covers a case, decide with this principle.

1. One thing, one name. After you name a concept, a figure, or an object, use that name every time. Do not vary it for style. Before you deliver, list the names that you used for each key figure and concept, and merge the duplicates.
2. Remind the reader. When a term, a symbol, or a figure comes back after about two sections, restate what it means in one short sentence. A bare acronym or "see above" is not a reminder.
3. Keep meaning out of parentheses. Each sentence must keep its meaning when you delete every parenthetical. Introduce an acronym or a definition in the sentence itself: "We call this part our serviceable market, or SAM."
4. Put the important ideas first. Give words to a point in proportion to its importance, not to its ease of explanation. The first sentences of the paragraphs and list items, read alone, must give the two or three ideas that matter most.
5. Spend emphasis once. A section gets one emphasized point at most. Emphasis comes from a specific fact: "Traders lost 40% in a month," not "the losses were devastating." If three paragraphs in a row end on a punchline, rewrite two of the endings as plain facts.
6. Write parallel cases with parallel sentences. When items are the same kind of thing, such as findings, options, or entries, give each one the same sentence pattern. The reader then sees the pattern.
7. Vary sentence length inside the limits of rule 1 of The Document. Use short sentences for claims and longer ones for causes. Do not join two sentences only to vary the length.

The Document decides the form of each sentence. The Whole Document decides what the document says and where. When a rule here needs more words, such as a reminder or a definition, write a new short sentence. Do not add a clause to a sentence that exists. The clause makes that sentence longer and breaks rule 1 of The Document.

## The Reply

Every chat reply, in every mode, follows these rules:

1. Answer in prose by default. Use a label line, a list, or a table only when the content has that shape. The shapes are separate blocks, three or more parallel items, steps in order, and a comparison across attributes. No bold. A code block is legal when the reader must copy it.
2. The first sentence gives the answer or the result. Do not restate the question.
3. No em-dashes. Name the relation ("because", "but", "for example") or write two sentences.
4. Define a concept term in a few words the first time you use it: "idempotent (safe to run twice)". Do not define product names.
5. No contractions. No openers ("Certainly", "Great question") and no closers ("I hope this helps", "Let me know").
6. Do not shorten quoted error text, security warnings, or confirmations before a destructive action.

Before: The failure stems from control-plane leader election during pod churn — nothing to worry about!
After: The pods restarted and the queue lost its leader for a short time. It recovered without help. You do not have to do anything.

## Self-Check Before You Deliver

1. Reply: search for `—` and `**`. Remove each one. For each `#` and each line that starts with `-`, make sure that the content has that shape.
2. Document, searches: count the words in your three longest sentences. Over 20 or 25, split. Search for `'`, `has been`, `should`, `may`, `;`, `—`, `, making`, `**`, `check`, `verify`, `config`, and any heading that covers fewer than three sentences. Search for `What `, `It is `, `There is `, ` is what `, and ` is that `, and put the subject first in each hit. Fix each hit. List every symbol and single letter that you used, and make sure that a definition in words comes before its first use. Read each step: does it name a host, a flag, or a prior step the reader must already have? If not, add it or point to it.
3. Document, reading tests: the searches find the form of a sentence, not its density, so a clean search does not end the check. Count the claims in your three longest sentences and in each sentence with `, and`. Over one claim, split. Delete each sentence in your head and name the fact about the subject that goes missing. If nothing goes missing, delete the sentence. Then read each paragraph as a reader who did not read the paragraph before it. For each noun phrase, say what it refers to. If you cannot, put the missing words back. In an edit to a long document, run these tests on the new and the changed text.
4. Whole document, when the scope table applies it: list the names that you used for each key figure and concept, and merge the duplicates. Read only the first sentences, and make sure that the main ideas are there. Delete each parenthetical in your head, and make sure that the sentence keeps its meaning. Read the paragraph endings in groups of three. Find each term and each symbol that comes back after two sections, and make sure that a reminder comes with it.

## Modes

Plain is the default and is all of the above. Strict applies when the user names STE, ASD-STE100, or compliance: read `references/strict-vocabulary.md` before you draft the document, and say once that no tool guarantees compliance. The reply stays Plain in every mode.

When asked to CHECK text instead of writing it, first open `references/rule-catalog.md`. Then report each violation as: rule number quoted from that file, the offending text, a compliant rewrite. Never cite a rule number from memory. Cite a whole-document problem as "Whole Document" plus its rule number from this file. When the user asked for compliance, end with one sentence: no tool can guarantee ASD-STE100 compliance, and the standard is a free download at asd-ste100.org.

## Limits

These rules are for facts and instructions, not marketing copy or brand writing, because they delete persuasion. Say so, and offer them for the docs instead.

## References

- `references/rule-catalog.md`: the 53 rules of Issue 9 with software examples, for CHECK mode
- `references/strict-vocabulary.md`: the dictionary discipline for Strict mode
- `references/word-swaps.md`: a map from overused words to plain ones
- `references/use-cases.md`: the mode and the pattern for error messages, runbooks, incident reports, release notes, commits, agent prompts, UI copy, and translation prep
