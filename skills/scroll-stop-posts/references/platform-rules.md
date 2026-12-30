# X and Threads rules

**Last checked: 2026-12-29.** If this is more than 30 days old, re-check the sources below before writing.

Labels used here: **Official** means read from the platform's own code, docs or newsroom. **Reported** means third-party only, so treat it with caution.

## X

### Limits
- 280 weighted characters for a standard post. A URL counts 23; emoji and Chinese, Japanese and Korean characters count 2. So do many symbols, including arrows and bullet dots. Official: https://docs.x.com/resources/fundamentals/counting-characters
- Free (unverified) accounts: 50 original posts and 200 replies a day. Official, checked 30 December 2026: https://help.x.com/en/rules-and-policies/x-limits
- Paid only: longer posts, editing a post, reply prioritization. Official, checked 30 December 2026: https://help.x.com/en/using-x/x-premium
- A limit on link posts for free accounts: none found in searches on 30 December 2026. Not confirmed either way. The two-link test in the news is Facebook's.
- Long-form Articles opened to all users on 25 December 2026. Reported, citing an X engineer's post: https://www.engadget.com/2356544/x-free-users-long-form-articles/

### Preview cut-off
- A post longer than 280 shows its first 280 in the timeline, then "Show more". Reported: https://techcrunch.com/?p=2482796

### Ranking
Official: https://github.com/xai-org/x-algorithm and its weights file https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs (copy read was synced 10 November 2026).

Each weight multiplies the model's predicted chance that a given viewer does that action. It does not multiply raw counts, so don't read "copy link 20, like 0.7" as "one copy equals 28 likes".

| Action | Weight |
|---|---|
| Share by copying the link | 20.0 |
| Reply (an extra mutual-follow boost of 15.0 also exists) | 5.0 |
| Quote | 5.0 |
| Share by DM | 5.0 |
| Follow the author | 4.0 |
| Share | 2.1 |
| Repost | 1.0 |
| Like | 0.7 |
| Time spent after clicking (continuous) | 0.385 |
| Click into post | 0.27 |
| Open a link | 0.2 |
| Click through to the author's profile (checked 30 December 2026) | 0.0 |
| Report | -234 |
| Mute author | -58.8 |
| "Not interested" | -53.1 |
| Block author | -31.2 |

- Bookmarks are not among the actions the README lists.
- For You drops posts older than 48 hours.
- Each further post from the same author in one feed is scored down, so several posts in a row compete with each other.
- Replies, reposts and posts from accounts the viewer doesn't follow are discounted.
- Link penalty: often claimed by third parties. None was visible in the part of the weights file read. Unverified either way.

## Threads

### Limits
- 500 characters per post; emoji count as their UTF-8 bytes. Official: https://developers.facebook.com/documentation/threads/posts
- No more than 5 links in a post (same page).
- A text attachment adds up to 10,000 characters. Official: https://about.fb.com/news/2025/09/attach-text-threads-posts-share-longer-perspectives/

### Preview cut-off
- Ordinary posts show in full in the feed; text attachments show a preview box to open. Reported only, Meta has not confirmed it: https://socialk.it/en/tools/threads-post-preview

### Ranking
Official, 7 December 2026: https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/

- Predicts for each viewer: like, reply, save, share, follow, time spent, scroll past. Expected skips, hides and mutes count against a post.
- No single signal decides. Past engagement, history with the author, and the post's topic, format and reactions matter most.
- Early performance affects how widely a post is recommended.
- Replies are posts too and can reach people who follow neither account.
- Meta's advice: share your own perspective or experience, be specific, use a relevant community or topic tag, post on trending topics while they're timely.
- Posts with a topic tag generally got more views (March 2025): https://about.fb.com/news/2025/03/new-threads-features-more-personalized-experience-you-control/

## What this means for drafts
- For follows: a profile visit adds nothing to reach by itself, so it is worth something when it ends in a follow. Lead with what the reader won't have seen and say plainly what a follower gets.
- Paid accounts get reply prioritization on X, so a free account's reply has to earn its place by adding something.
- Write something a developer would send to a colleague, and that two informed people could answer differently.
- Post once and stay around to answer early replies.
- A thoughtful reply under a busy post is a second route to reach on Threads.

## How to re-check
Read the official pages above, then search for "X algorithm changes" and "Threads ranking changes" for the current month. Update the date and say what changed.
