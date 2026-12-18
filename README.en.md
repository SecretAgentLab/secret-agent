# Secret Agent

[Français](README.md) · [Start here](commencer/premier-pas.md#english) · [Glossary](commencer/glossaire.md)

**Understand AI. Stay responsible for what it does.**

An assistant reads “refund requested” and writes “refund approved”.
Would you send that message? Before asking for a better answer, find
the word the assistant had no evidence for.

**[Try the first exercise](commencer/premier-pas.md#english)** · No code,
installation, personal data or AI account required.

## What do you want to do?

| Your goal | Start here |
|---|---|
| I am new to AI | [Check a claim against a source](commencer/premier-pas.md#english) |
| I use an assistant | [Pick an instruction to copy](prompts/README.md#english) |
| I build agents | [Compare roles and permissions (French)](gouvernance/matrice-acces.md) |
| I write code | [Test the call log](code/README.md#real-code) |
| I lead a team | [Choose what to automate and how to review it](commencer/premier-pas.md#teams) |

A prompt cannot revoke permissions. To summarize a message, start without
mailbox access. To send one, require approval in the application itself.

## Where does this material come from?

My background is in IT support. I have built and run my own agents since
February 2026. These [27 incidents](incidents/README.md#incidents-in-depth)
show what went wrong and what changed. The index is bilingual, the
individual reports are in French.

[Case study (PDF, French)](etude-de-cas.pdf) · [Contribute](CONTRIBUTING.md#english) · [Report privately](SECURITY.md#english)

## Historical figures (recounted on November 14, 2026)

| Measure | Value |
|---|---|
| Active agents | 10 |
| Skills on the main profile (12 from a shared catalog, 109 custom) | 121 |
| Unique skills across the whole fleet | 203 |
| Active scheduled tasks (33 total, 2 paused) | 31 |
| Internal wiki entries | 81 |

## The 10 agents

[Morpheus](agents/morpheus.md) · [Trinity](agents/trinity.md) ·
[Neo](agents/neo.md) · [Atlas](agents/atlas.md) · [Lingua](agents/lingua.md) ·
[Warren](agents/warren.md) · [Joshua](agents/joshua.md) ·
[Aria](agents/aria.md) · [Orson](agents/orson.md) · [Hermes](agents/hermes.md)

## Org chart

![Org chart: Governance overseeing Leadership committee, Experts, Generalists](assets/organigramme.svg)

Three levels, not two side-by-side circles: the leadership committee steers
and arbitrates, Experts each own a dedicated domain, Generalists (Orson,
Hermes) have no domain of their own and serve on demand. Governance
oversees all three levels both ways: no agent is above the audit, the
leadership committee included.

One agent only, Trinity, can ask another agent a precise question without
handing it a full task: Neo for simple execution, a Generalist on demand,
or Morpheus for reinforced judgment. The agent asked always answers with
its real expertise; if it is the wrong fit, it says so and recommends
another agent, and I validate the next one myself, never a self-redirecting
chain. Every call is logged.

Each agent has its own scope, its own memory, and does not see the other
agents' data by default. Access details: `gouvernance/matrice-acces.md`.

## A typical day

In the morning, an agent compiles the weather, the day's agenda, and pending
tasks into a single message, without me asking. During the day, one-off
requests (support, research, writing) go through conversation. In the
evening, a second agent summarizes what got done, what is still pending, and
prepares the next day. In between, scheduled tasks run on their own: news
monitoring, backups, system health checks. Real anonymized example:
`exemples/briefing-matin.md` and `exemples/journal-tache-planifiee.md`.

## Governance

The [access matrix](gouvernance/matrice-acces.md) describes intended
boundaries, not proof of enforcement. Compare actual permissions with
this [audit sample](gouvernance/audit-exemple-anonymise.md) in French.
Try the [instructions and checks](gouvernance/regles-a-copier.md#stay-in-control-of-your-ai)
or [inspect the code](code/README.md#real-code).

## What broke

Five real incidents, picked from 27 found since February 2026. The full
story, told, in PDF: `etude-de-cas.pdf` (French). Full technical detail
per incident, template Problem/Symptoms/Consequences/Fix/Rule:
`incidents/` (27 of 27 published).

**May 3, 2026.** A file search was launched blocking in the main session
instead of being detached in the background. *Cause*: no rule distinguished
short tasks from long ones. *Fix*: any task over 30 seconds now runs in the
background, with an immediate acknowledgement. *Rule that came out of it*: an
agent must never go silent for more than a few seconds, even mid-task.

**May 3, 2026 (second incident that day).** A long-task protocol, entirely
invented by the agent (upfront announcement, automatic progress checkpoints,
process locking), was put in place without any instruction asking for it.
*Cause*: an initiative taken to anticipate an assumed need, never validated
by me. *Fix*: the protocol was entirely removed the same day. *Rule that came
out of it*: an agent does not invent its own protocol, it executes what is
asked and flags what it proposes before applying it.

**May 17, 2026.** Two chained messages arrived out of order, one of them
duplicated. *Cause*: a failed send was blindly retried as a whole batch
without checking which of the two had actually gone through. *Fix*: after any
chained send, check individually what landed before retrying anything.
*Rule that came out of it*: never blindly retry a whole batch because one
item in it failed.

**June 1, 2026.** An internal audit found that every scheduled task was
running with zero failure alerting configured. *Cause*: each task had been
built to work, but nobody had planned for the day it would silently fail.
*Fix*: an alert now fires on any failure. *Rule that came out of it*: a task
that succeeds today must also plan for the day it fails.

**November 14, 2026.** Installing a library for a simple test silently
changed the voice model choice for the entire fleet, with no configuration
saying so. The same incident revealed that a model documented for months had
in fact never run, for lack of a valid credential. *Cause*: the system
automatically prefers a local resource the moment it is detected, with no
warning. *Fix*: the model choice is now pinned explicitly; no more letting an
implicit default decide. *Rule that came out of it*: whatever is not
explicitly pinned will eventually drift on its own, silently.

## Limits and honesty

What I did not build myself: the agent runtime, the underlying language
models, the messaging infrastructure. These are existing, excellent tools
that I use.

What is genuinely mine: the two-circle architecture, the role split, the 121
custom skills that encode my own rules and lessons learned the hard way, the
governance guardrails, and the operating discipline that produced the five
incidents above, and their fixes.

What remains fragile: governance matured over time, not from day one. The
first months mostly produced attention errors (wrong channel, wrong format),
not infrastructure failures. A system like this still needs constant human
oversight: it does not self-correct, I write every rule after every failure.

## And in a company?

Start with a measurable process, not a model choice. [Audit, integrate
and govern](commencer/premier-pas.md#teams): try fictional cases, compare
with manual work and name the person who can stop the automation.

## Contact

[LinkedIn](https://www.linkedin.com/in/matthieulentin) · secretagentlab@agentmail.to
