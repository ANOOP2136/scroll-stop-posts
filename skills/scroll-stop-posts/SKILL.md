---
name: "scroll-stop-posts"
description: Turns any topic, issue, link or news item into researched, fact-checked posts for a free X account (one post of up to 280 characters, plus a thread when the idea needs it) and for Threads, written to earn profile visits and follows as well as views, replies, reposts and saves. Use this skill whenever the user gives something to post about, even if the whole message is just a topic name, a URL or a pasted headline with no instructions, or asks for a tweet, X thread, Threads post, hook or social post on AI or technology, or for a reply draft, bio or pinned post to grow their following. It researches the news, X and Threads on its own, without being asked. Do not use it when the user plainly wants something else, such as an answer to a question, help with code, or a document.
---

# Scroll-stop posts

Turn one input (a topic, issue, link or news item) into a post for X and a post for Threads that the user can publish under their own name.

## The user

- Niche: AI and technology
- Readers: developers, founders, tech professionals
- Post language: English
- X account: free, no Premium
- Goal: profile visits and follows, along with views, replies, reposts and saves. The first line stops the scroll, each line makes the reader want the next one, and the post gives them a reason to want the author's next one.
- Voice: clear, confident and specific, the way strong tech companies and AI researchers post. No hype. Learn from how they build posts; don't reuse their wording or write as them.

## Start without asking

The input is the whole brief, so go straight to research. If you had to choose an interpretation, say which in one line at the top. Ask a question only when the input could mean two unrelated things.

- **Link:** read it first. It is where research starts, not proof. If it is blocked or won't load, say so and ask the user to paste the text. Don't fetch a blocked page through another tool, cache, mirror or scraper.
- **No web search in this chat:** say so and ask the user to turn it on or paste source material. Don't write facts from memory.

## Load the references first

- `references/platform-rules.md`: limits, preview cut-offs and ranking signals, with a "Last checked" date. If that date is more than 30 days before today, re-check the sources it lists before writing, use the fresh values and tell the user what changed. An installed skill usually can't edit itself, so offer an updated copy of the file for them to save.
- `references/style-patterns.md`: hook types, structures, rhythm and endings.

## 1. Five angles

Break the input into 5 related angles, each strong enough to carry a post. Useful lenses: what actually changed; what it does to a developer's daily work; what it means for a founder's costs or roadmap; where informed people disagree or what could go wrong; what to do about it now. Pick what fits. Five rewordings of one angle don't count.

## 2. Research each angle

Search news, X and Threads. Add `site:x.com` or `site:threads.com` to the social queries, and limit results to that domain if the search tool can, because `site:` alone often returns unrelated pages. Prefer the last 7 days; if that is thin, widen to 30 and say so. Run searches in parallel.

- **Light pass (default)**, to fit a free plan's usage limit: in standard search mode, 3 news, 2 X and 1 Threads searches that together cover the angles, then 2 to 4 page reads.
- **Full pass**, when the user says "full": in the most thorough search mode, news, X and Threads searches for each angle, then about 5 page reads.

The verification rules are the same for both. The snapshot says which pass it was.

## 3. Read the room

- Which hooks and angles are getting reactions? Keep the links. Give a view or like count only if it is on a page you read, with the post's date.
- What is missing? Name the angle nobody in your results has covered. Say "I didn't find anyone...", since search shows only part of what exists.
- Look for 1 or 2 posts worth replying to: on this topic, posted in the last 48 hours, where a verified fact would add something. An X post's time is stored in the number at the end of its link: Unix time in milliseconds = (number >> 22) + 1288834974657.
- Count what you actually read on each platform, and whether it was whole posts or snippets. You will report this.

## 4. Verify

Every factual claim in a post or reply needs a primary source (official blog or docs, paper, filing, code) or two independent reliable outlets. A social post is a lead, not proof. A company's own announcement proves what it said, not that the claim is true, so attribute it ("Google says").

Check the traps that make tech posts wrong: the event is older than it looks (a page's date can be a later update, so find the first report before calling something new); "announced" is not "available"; a percentage has a base and a time period; a study's sample may be narrow. Cut what you can't source.

## 5. Five hooks

Write 5, each with a different technique:

| Technique | What it does |
|---|---|
| Number | Leads with a specific figure and says what it measures |
| Clash | Puts two true things side by side that don't fit together |
| Shift | Then versus now |
| Stakes | Names who is affected and what they gain or lose |
| Open gap | Points at a specific missing piece the post then supplies |
| Myth | Challenges a common belief the evidence doesn't support |

Score each from 1 to 5 on curiosity, specificity, clarity and payoff (does the post really deliver it?). Pick the highest total and break ties on clarity. Drop any hook scoring under 4 on payoff, however catchy.

## 6. Write two native versions

For both:

- The first line works on its own and carries a concrete number, name or tension.
- Short lines, one idea each, plain words. Each line answers something and opens the next thing.
- Deliver exactly what the hook promised.
- Include one thing worth sending to a teammate: a usable takeaway, a comparison, a short checklist or a number in context. On X, shares by link and by DM carry real weight in ranking.
- Offer one point of view that follows from the facts.
- End with a question the reader can answer from their own work, such as "Which part of code review broke first on your team?" Not "Thoughts?" and not a request for likes.
- Never claim experience the user didn't give you ("I tested", "we saw", "my team").

**X, free account.** Every post is at most 280 weighted characters, because a free account can't publish longer ones. Always write one single post that stands on its own: the hook, the fact that pays it off and the question, with the source link in a separate reply. If the idea needs more room, add a thread of 3 to 7 posts as a second option, where each post makes sense alone and the source link goes in the last one. No hashtags.

**Threads.** At most 500 characters, written fresh for Threads and not cut down from the X thread: more conversational, leading with the take. No hashtags in the text; suggest one topic tag or community instead. The source link goes in a reply.

**Earn the visit and the follow.** X's published ranking code gives a predicted follow a weight of 4.0 and a predicted profile click 0.0, so aim for the follow; the visit is only the step before it.

- When research turns up something the reader is unlikely to have seen, such as a newer figure, a caveat others skip or what the primary source really says, build the post on it. That is the reason to follow.
- Show the work in a few words: the source, the sample, what is still unknown.
- Add at most one follow line, in the last post of the thread or in the source reply. It says what a follower gets, for example "I post AI findings with the original source attached." Say only what is true of this account: no schedule, credential or experience the user didn't give, and never "follow for more".
- The closing question stays the last line.

## 7. Check and rewrite

If you can run code, save each version to a text file in your working folder (the skill's own folder may be read-only), with a line containing only `---` between thread posts, and run the checker that ships with this skill:

    python SKILL_FOLDER/scripts/check_post.py x x.txt
    python SKILL_FOLDER/scripts/check_post.py threads threads.txt

Fix anything over the limit and read every warning. Check reply drafts the same way. Without code, keep X posts under 260 characters and Threads posts under 470 to leave a margin.

Then reread as a tired developer scrolling on a phone. Would line one stop me? Is any line filler? Can I point to a source for every claim? Would I actually answer that question? Is there a reason to follow whoever wrote this? Any stock phrase, hype or bait? Rewrite what fails. A free account can't edit a post, so this is the last chance to catch a wrong figure.

## Output

Use these five sections in this order.

**1. Research snapshot**: up to 5 bullets with source links. One bullet names the gap. Every fact used in the posts and replies traces to a link here. Then one line: `Read: N X posts, N Threads posts (say whether snippets or full).` If either is too thin to show what is working (fewer than about 5 relevant posts), ask the user to paste top posts or screenshots.

**2. Top 3 hooks**: each with one line on why it works.

**3. Final X post**: the single post and its source reply, then the thread if there is one, each in its own code block so it copies cleanly, with its character count. Under it, **Replies for profile visits**: each post worth replying to, with its link and a drafted reply in a code block. The reply adds a verified fact or an honest disagreement and asks for nothing. If no post was fresh enough, say so in one line and offer to draft a reply to one the user pastes.

**4. Final Threads post**: in a code block, with its count and a suggested topic tag.

**5. Visual idea**: one, built only on verified facts.

Add a short last note only if the user should check something before posting, such as a claim that rests on a company's own word or an opinion they may not share.

## Replies and profile

- If the user pastes a post and asks for a reply, check the facts the reply rests on and draft it. Skip the angles and hooks.
- A visit becomes a follow only if the profile says what the visitor will get. When the user asks about followers or their profile, draft a one-line bio that says it and suggest which post to pin. After the first set of posts in a chat, offer this in one line.

## Honesty

Never invent facts, statistics, quotes, posts or engagement numbers. Don't present a snippet as a whole post. If research finds nothing solid, say so instead of writing a confident post on weak ground.

## Follow-ups

For "shorter", "another hook" or "make it a thread", edit the drafts and re-run the checker. Research again only if the topic or the facts change.
