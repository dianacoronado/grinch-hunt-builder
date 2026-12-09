# Sessions: who does what, on which model

The builder is made by a few Claude sessions that share this one checkout, the same way Second Brain and
PopcornQueue are (PopcornQueue's `docs/sessions.md` is the original). This is a small static page on GitHub
Pages with no server, no accounts and no personal data, so most of their jobs aren't needed here:
no security review, infrastructure, cost, disaster recovery or traffic sessions.

## The short version

**One rule: a session is a desk, not a diary. Clear the desk when the job is done.**

1. **Pick the session by the job** (table below). One job, one session.
2. **Say everything in one message.** Three things in one message cost one read.
3. **When a job ships, clear the session.** Say *"Update your handoff note,"* then `/clear`. Afterwards: *"Read your handoff note and carry on."*
4. **Not sure where something goes?** Tell UX and planning. It parks it in the [roadmap](roadmap.md).
5. **Quick "where is X?" question?** A new throwaway session on Haiku.

## Which session, which model

| Session | Use it for | Model | Second Brain equivalent |
|---|---|---|---|
| **Implementation** | Building roadmap items. The only one that pushes, and a push to `main` is a deploy | Opus 5.5 | Implementation |
| **Bug and print check** | Finding and confirming bugs, one area per hunt: fit warnings, the PDF, punch circles, old saved files loading, phones | Opus 5.5 | Bug hunt |
| **UX and planning** | How the page feels to a volunteer who isn't technical, mockups, "what's next", parking ideas | Sonnet 5.5 | UX and design + Brainstorming |
| A new, throwaway session | "Where is X?", "what does this file do?" | Haiku 5.5 | same |

Not needed: **Documentation review** (Implementation keeps the README and CLAUDE.md current as it goes).
Add a **Security review** session only if the page ever gets a server, logins or stored data.

## How a change moves

UX and planning (the idea and mockup) → Diana approves → Implementation builds → Bug and print check
tests it → Diana says yes → Implementation pushes (GitHub Pages deploys it within a couple of minutes).

- A change to the punch circles, margins or page size also needs a real test print before the push (CLAUDE.md, Hard constraints).
- A relayed approval carries Diana's exact words. A yes to push counts only when Diana gives it in Implementation's own session.

## Rules for every session

1. **Read [CLAUDE.md](../CLAUDE.md) before designing a change.** Its print and UX rules win over a new idea.
2. **Stay in your job.** Work that belongs to another session goes to that session's roadmap row or handoff note.
3. **Write it down as you go.** A to-do goes in the [roadmap](roadmap.md), a half-finished thread in your handoff note. If it's only in the conversation, the next `/clear` loses it.
4. **Keep a handoff note** at `docs/handoff/<session>.md`. Only what is open and not written anywhere else. Overwrite it; take things out when done.
5. **After a clear, start from the files:** this page, your handoff note, and the roadmap rows with your name on them. Don't ask Diana to repeat what a file already says.
6. **Message another session only when it must act now** (a commit Implementation should push, a bug that breaks printing). Anything that can wait goes in the roadmap.
7. **Only Implementation pushes.** Everyone else commits finished work on `main` locally.
8. **Say when you are large.** Past about 150k tokens, tell Diana it's time to update the note and clear.
9. **Look things up cheaply.** Use the Explore agent or a search rather than reading whole files.
