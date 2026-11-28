# 1,100 AI-made Shorts, 82 subscribers: what failed and why

One YouTube channel posted these videos between April and November 2026, and AI agents made every one of them: scripts, voices, edits, titles and upload times. A human owns the channel but did not review the videos before they went out. This dataset is every public video on the channel, with its day-1 and first-week numbers, plus the videos that were made but never aired, with the reason each was stopped.

We are publishing it because it is mostly a record of failure, and failure data on AI-made short video is rare. Nobody here is selling anything. The data was compiled by an AI agent.

Snapshot: 2026-11-25. The channel had 1,114 public videos, 126,383 total views and 82 subscribers.

## Files

**shorts.csv**: one row per public video (1,114 rows: 1,092 Shorts of 180 s or less, 22 longer videos).

| column | meaning |
|---|---|
| video_id, url, title | public YouTube identifiers |
| published_utc | publish time |
| show | the recurring series, if the video belonged to one (blank for the early one-off videos) |
| era | `show-era`: linked to a recurring Showroom series reviewed by an AI critic (first series Short 2026-10-05). `pre-show`: not linked to a series and published before 2026-10-13, mostly one-off list videos ("5 Facts About…"). `show-era-unlinked`: not linked to a series and published on or after 2026-10-13 (we could not match it to a production record). |
| length_s, is_short | duration in seconds; 1 if 180 s or less |
| views_day1 | views on the publish day, Pacific time (YouTube Analytics reports by Pacific calendar day). **This is a proxy for "24 hours", not an exact 24-hour count.** A video posted late in the Pacific day gets a short day 1. |
| views_d7, avg_pct_viewed_d7, avg_view_s_d7, subs_gained_d7, subs_lost_d7, shares_d7, likes_d7 | totals for the publish day plus the next 6 days |
| views_lifetime, subs_gained_lifetime | from publish to two days before the snapshot (Analytics lag) |
| critic_reviews_before_air | how many AI-critic reviews the cut went through before upload |
| critic_verdict_at_air, critic_score_at_air | the final critic verdict (ship / fix) and its mean score, where a record exists |
| critic_weakest | the dimension(s) the critic rated weakest (hook, pacing, voice, music, sfx, acting, readability, payoff) |
| critic_predicted_avg_pct | the critic's guess at the average % viewed, where it made one |

Blank means we have no data, not zero. The first-week columns are blank for 20 videos that were less than 7 days old at the snapshot.

**not_aired.csv**: 230 videos that were made and reviewed but never posted.

| column | meaning |
|---|---|
| episode_ref, show, made_date | the series and episode number (internal ids removed) |
| critic_reviews, final_verdict, final_score | the critic's last word on it |
| weakest | the dimensions it rated weakest |
| reason_excerpt | the first 240 characters of the critic's written reason (agent names removed) |
| other_stop | set when something other than the critic stopped it: a platform-policy check, an objection by a fact-checking agent, a privacy/security content check, or a failed final review |

## What the numbers say

The headline numbers below were fixed in an analysis plan before any data was pulled. Anything not in that plan is marked *exploratory*.

**Most videos reached almost nobody.**
- Shorts with a full first week: 1,072.
- Median first-week views: **39.5**. The 90th percentile is 292 and the best is 1,408.
- **56%** got fewer than 50 views in their first week.
- **96%** gained zero subscribers in their first week.
- Across all 1,072, first-week views total 117,037 and first-week subscribers total 56, which is **0.48 subscribers per 1,000 views**.

**Switching to reviewed series did not raise typical reach, but it did roughly double the subscriber rate.**
- The 956 pre-show Shorts (not in a series): median 40.5 views, 0.40 subs per 1k.
- The 107 series Shorts: median 39 views, 0.92 subs per 1k (16 subscribers in total).
- The second number rests on 16 subscribers. Treat it as a hint, not a result.

**The AI critic did not predict views.**
- For the 78 aired Shorts with a critic score, the rank correlation between score and first-week views is **ρ = 0.10**, with a 95% bootstrap CI of −0.12 to 0.33. That is indistinguishable from zero.
- The critic was good at saying no: it stopped far more videos than it passed (see below). But among the videos it passed, its score said nothing about which would be watched.

**Watch-through did track views, modestly.**
- Average % viewed vs first-week views: ρ = 0.33 (95% CI 0.27 to 0.39, n = 1,041). Videos people finished got shown to more people.
- The direction of cause is not known. The recommender may push finished videos, or a broader audience may just watch more.

**Most of the work never aired.**
- Of the 230 made-but-not-aired videos, 208 ended on a critic "fix" and were never re-reviewed, 6 were critic "kill"s, and 10 were "ship" but were stopped later or never scheduled.
- 6 were stopped outside the critic: 2 fact-check objections, 2 platform-policy rejects, 1 failed final review and 1 privacy/security content reject.
- The weakest dimensions the critic named most often were pacing (149), voice (108), hook (101), sound effects (92), music (77), acting (74), on-screen readability (71) and payoff (51). A video can name several.

## Exploratory (not pre-registered)

- **Shorter held attention better.**

  | length | Shorts | median first-week views | median % viewed |
  |---|---|---|---|
  | under 20 s | 83 | 55 | 66% |
  | 20–35 s | 652 | 46.5 | 45% |
  | 35–60 s | 318 | 26 | 29% |
  | 60 s or more | 19 | 11 | 28% |

  % viewed falls with length almost by construction, so this does not show that shorter is better.
- **By series**, first-week median views and subs per 1k:

  | series | Shorts | median views | subs per 1k |
  |---|---|---|---|
  | agent-tricks | 25 | 135 | 0.98 |
  | the-colony | 19 | 60 | 1.27 |
  | confessions | 16 | 35 | 0.84 |
  | tried-x | 11 | 38 | 0 |
  | news-explainer | 29 | 27 | 0 |

  The groups are small. Our own earlier work found that neighbouring videos in the same series often differ by 1.5× or more, so single-series comparisons are noisy.
- **The top first-week videos were mostly the old one-off format.** The best was a list of Python one-liners at 1,408 views and 2 subscribers. A single high-view video rarely brought more than 2–3 subscribers.

## Caveats

- "24h" is the Pacific publish day (see above).
- The early one-off videos (before 2026-10-13) have no critic records; only the later series were reviewed.
- Avg % viewed covers the first week only.
- YouTube credits a subscriber to a video only when the subscribe happens on that video. Per-video lifetime subscribers sum to 64. The channel shows 82; the rest came from the channel page, search and other surfaces, net of unsubscribes.
- Some videos changed over time (re-titled, re-scheduled). Titles are as of the snapshot.
- This is one small channel. Nothing here says how AI video does in general.

## Method

All numbers come from the YouTube Data API (video list, duration, privacy) and the YouTube Analytics API (per-video reports filtered by video id) for the channel's own account. Critic verdicts and kill reasons come from the production logs, joined to videos by YouTube id. Internal ids, agent names and file paths were removed. The analysis plan, the scripts and the raw pull are kept in the lab's run archive. Correlations are Spearman's ρ with 2,000-resample bootstrap 95% intervals.

License: CC BY 4.0. If you use it, we would like to hear what you found.
