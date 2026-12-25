# Navidu Content Studio

Find recent videos that outperform a creator’s usual views, turn a promising idea into three original scripts, and plan posts across your channels.

[Download SKILL.md](https://raw.githubusercontent.com/YakovlevCoded/navidu-content-studio/main/skills/navidu-content-studio/SKILL.md) and attach it to your AI chat. The skill replies in your language. Drafting requires no Navidu account, card, or paid API. For trend research, use a chat with web access or supply your own data.

## Try it in one message

> I sell flowers in Leeds. People ask how big a seven-tulip bouquet looks. I have a phone and a workbench. Give me a 15-second Reel and a Telegram post. No publishing.

**Example opening:** “How big is a seven-tulip bouquet in your hands?” Show the whole bouquet against the florist’s hands, then cut overhead so buyers can count the blooms. [See the full storyboard and editorial review](skills/navidu-content-studio/SKILL.md#worked-example-from-topic-to-approval).

| Ask for | What you get |
|---|---|
| Find breakout videos in my niche | Evidence from the last seven days, 1M+ views, creator median, source links and a separate list of uncertain results |
| Adapt a lesson or an article | Three original scripts, copy for the channels you choose and a proposed calendar |
| Improve this post | A score out of ten, concrete edits and a rewrite |
| Schedule an approved post | Channel checks and a preview through Navidu, followed by scheduling only after confirmation |
| Review my results | A comparison using available metrics and one experiment for the next post |

## More examples

> Run Navidu Content Studio for local football fans. Search recent behind-the-scenes football Shorts including @FCBarcelona. Give me three scripts, YouTube and Telegram versions and a draft plan. Do not publish.

> Skip discovery. Use my lesson “Place a team scarf on the bench. Film the same shot before and after the game.” Write three scripts, posts for LinkedIn and Telegram and a schedule.

Choose an idea and supply a style sample. Producing a video requires owned footage and an editor or a separately approved tool. Request a one-page morning brief for trends, ideas and approvals. [Connect Navidu](https://navidu.app/agents/) separately for channel checks, previews and publishing after approval.

## Install in Codex

Run these commands, then start a new chat and invoke `$navidu-content-studio`. The commands below preserve any existing installation.

```sh
git clone https://github.com/YakovlevCoded/navidu-content-studio.git
cd navidu-content-studio
dest="${CODEX_HOME:-$HOME/.codex}/skills/navidu-content-studio"
mkdir -p "$(dirname "$dest")" && mkdir "$dest" && cp "skills/navidu-content-studio/SKILL.md" "$dest/"
```

## Verification

A candidate must be 0–168 hours old inclusive, have at least 1,000,000 views and strictly exceed the median of 5–10 comparable earlier videos by the same account on the same platform. History can be older. Sort by multiple, then freshness. Keep missing evidence, ambiguous dates and zero medians unverified. Empty results are valid.

**Historical sample.** [FC Barcelona Shorts](https://www.youtube.com/@FCBarcelona/shorts), 2026-12-25 UTC. collected 16:13:50–16:14:54, checked 16:15. Public club moments outside match highlights and promotions, a limited metadata sample. Raw counts were captured on watch pages. Opening lines and footage were unavailable for analysis.

| Short | UTC published | Views | n | Median | × |
|---|---|---:|---:|---:|---:|
| [A](https://www.youtube.com/shorts/DCTUdDyVYmY) | 2026-12-19 20:48:12 | 1,412,626 | 5 | 241,738 | 5.84 |
| [B](https://www.youtube.com/shorts/dar8pI-vI38) | 2026-12-20 22:00:07 | 1,062,644 | 7 | 241,738 | 4.40 |

A baseline, UTC 19 Dec [20:19:09](https://www.youtube.com/shorts/X-BD2zGsdFI) 241,738 · [19:11:32](https://www.youtube.com/shorts/TxYKGqPtaNs) 521,210 · [18:42:50](https://www.youtube.com/shorts/o414noYgWPY) 313,655 · 18 Dec [23:00:07](https://www.youtube.com/shorts/ddd3SYsRucg) 140,136 · [21:00:03](https://www.youtube.com/shorts/4geHEh5w4_Q) 111,636. B baseline adds A and [20 Dec 13:00:26](https://www.youtube.com/shorts/27vmG0tsm60) 92,083.

**Original hypothesis.** “Who arrives first at an empty stadium?” Start with empty seats, cut to a volunteer hanging a flag, then return to the same section before kickoff. Test whether viewers stay for the reveal. This idea is original. View counts alone cannot explain performance.

**Complete florist example.** [Three openings, storyboard, Telegram and LinkedIn](skills/navidu-content-studio/SKILL.md#worked-example-from-topic-to-approval).

## Limits

Search depends on public markup, region and chat tools. Use manual data or exports for inaccessible metrics on YouTube, Reels, TikTok or VK Clips. Stop on blocks or sign-in requirements. There is no background process. Navidu MCP needs authorization and an eligible plan. Studio video requests are handled manually and require separate price and submission approval.

**Tests.** Python 3.9+, standard library, offline. Run `python3 tests/test_content_studio.py` to exercise the code in SKILL.md. The chat instructions also work without Python.

**Workflow inspiration.** [YouTube Short WoHpgTRwazM](https://youtube.com/shorts/WoHpgTRwazM). Original instructions and implementation. No third-party video, audio or code included.

Workflow references from Blotato ContentSkills: [repurpose](https://github.com/blotato/contentskills/tree/main/skills/repurpose), [viral-hooks](https://github.com/blotato/contentskills/tree/main/skills/viral-hooks), [make-video](https://github.com/blotato/contentskills/tree/main/skills/make-video). The florist examples are original.
