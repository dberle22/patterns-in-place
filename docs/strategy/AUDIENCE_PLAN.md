# Audience plan

**Status:** Active. Drafted 2026-12-24; Dan settled the decisions on 2026-12-28 (see [Decisions](#decisions-settled-2026-12-28)). The work is tracked in Backlog milestone m-14.
**Naming:** the stream is now called **Chart of the Day** (formerly Chart a Day). The names are internal; folder, Backlog project and older docs keep the old name.
**Replaces:** the planned follow-up session on Chart a Day posting cadence and platforms.
**Read with:** [PUBLISHING.md](PUBLISHING.md), [OUTREACH_TRACKER.md](OUTREACH_TRACKER.md), [the launch checklist](../../public-cbsa-panel/launch/POSTING_CHECKLIST.md) (pip-18).

Where we start: a Substack with the New York pieces and few readers, about 10 Chart a Day charts on X with few followers, nothing on Bluesky, and the v2026.2 panel ready to launch.

Labels used below: **[checked]** means I looked it up on 2026-12-24 (sources at the end). **[weak source]** means checked, but the source is a marketing blog or one creator's anecdote. **[opinion]** means my judgment, not verified.

---

## The short version

1. **Substack is home.** Every post on every other platform points back to it. It's the only channel where you own the list.
2. **Find readers in places that already have them,** not by growing followers from zero. In order: New York readers through local communities, data people through the panel's channels, then urban economists, reached slowly with replies.
3. **Chart of the Day is three charts a week,** posted to X and Bluesky at once, each one also a Substack Note. Daily posting alongside a full-time job won't last, and the Phase 1 exit only needs a cadence that holds.
4. **Launch the panel through the channels that don't need followers** (NICAR-L, DuckDB communities, a TidyTuesday proposal) on the current schedule. **Move the X thread back 2–3 weeks,** so it lands on an account that has been posting.
5. **Data Is Plural looks dormant.** Its last edition was 2025-08-27 [checked]. The TidyTuesday proposal takes its place.

## 1. Who the audience is

| Candidate | Fit with what you make | Reachable from zero? | What brings them in | Rank |
|---|---|---|---|---|
| **New York readers** (upstate especially) | High for the NY series, low for everything else | **High.** Local subreddits and local news care about their own place, and a piece that names their city gives them a reason to click [opinion] | Series pieces about their region; charts that name their city | **1 for subscribers now** |
| **Data journalists and civic data people** | High for the panel (a citable, documented, free dataset), medium for analysis | **Medium-high.** Their channels (NICAR-L, TidyTuesday, newsletters) judge the work, not the poster's follower count [opinion] | Release notes, quickstarts, documented caveats | **2** |
| **DuckDB and data engineering people** | High for the panel and the build story, low for urban findings | **High.** The communities are small and showcase user projects; MotherDuck's monthly newsletter has a community spotlight [checked] | "935 CBSAs, one Parquet file, one query"; how it's built | **3: easy to reach, but they rarely become Substack readers** [opinion] |
| **Urban economists and policy staff** | **Highest.** This is the [decided primary reader](../decisions/2026-06_metro-deep-dive-audience.md) | **Low.** They read through a few large accounts and their own networks; you reach them second-hand, after the others share your work [opinion] | Findings with a clear method; a panel they can cite | **4 now, the destination later** |
| **R and data viz people** | Medium. They like the charts and the craft more than the findings | **Medium.** TidyTuesday takes dataset proposals; #rstats is active on Bluesky [checked that TidyTuesday takes them; the rest is opinion] | A TidyTuesday week built on the panel | **5: one well-chosen move, not a lane** |

The economists are who you're writing for, and the others are how they'll hear about you. Policy staff and academics tend to trust work that journalists, data people and their own colleagues have already passed around [opinion].

## 2. Platforms

What can last alongside a full-time job: **about 3 hours a week on distribution**, not counting the writing [opinion; your call, see Decisions].

| Platform | Role | For whom | Effort |
|---|---|---|---|
| **Substack** | **Home.** Long pieces, a monthly chart roundup, Notes as its built-in social feed, and recommendations | Everyone; it's where a follower becomes a subscriber | Pieces as they come; 3 Notes a week |
| **X** | Chart a Day, launch threads, replies to housing and urban econ accounts | Urban econ and housing people, some journalists | 3 posts a week plus daily replies |
| **Bluesky** | Cross-post Chart a Day from now on rather than "later" | Journalists, academic economists, urbanists, #rstats | Near zero: the same post as on X |
| **Reddit** | Occasional and place-specific: NY subreddits for NY pieces, r/dataisbeautiful for the strongest single chart | New York readers, general data audience | 1–2 posts a month |
| **LinkedIn** | One post per long piece or release; the technical and semantic-layer posts land here | Career network, data engineers | 1–2 posts a month |
| **Communities** (DuckDB Discord, MotherDuck Slack, NICAR-L, Cloud-Native Geospatial Forum) | Release-driven, not routine | Data people | Join and read now; post when you have a release or a build write-up |

**Why Bluesky now, not after 30 posts:** journalists there are far more active (81% had posted in the past month, against 42% on X) [weak source]. Urbanists and economists have organized there: Planning magazine covered urbanists' move, there are starter packs for urban economists and economic geographers, and RePEc keeps a daily-updated list of housing economists on Bluesky [checked]. X is still much bigger, and Bluesky's own usage fell over the past year [weak source]. Posting the same chart to both costs about two minutes, and eight weeks of identical posts will show which one works for you.

**Skip for now:** Threads, Mastodon, Instagram, Medium, and your own blog. Substack already does the blog's job.

## 3. How people with no following get their first readers

| Practice | What I found | Label | Use it? |
|---|---|---|---|
| **Substack Notes and recommendations** | Several writers say most of their early subscribers came from Notes (60–70% in two accounts). Recommendations are said to work at 40 subscribers as well as at 4,000. Posting three or more times a week beat posting occasionally | **[weak source]** (writers and the companies that sell them growth tools) | Yes: every chart also goes up as a Note. Recommend 3–5 Substacks you actually read in urban econ, housing and NY |
| **Replying with charts** to larger accounts | The outreach tracker already plans this ("replies with charts > original posts"). One viz writer's traffic spikes all came from bigger accounts linking to them. Nothing I found tests reply tactics | **[opinion]**, with a weak source | Yes, 15 minutes a day: reply with something useful, not a link to your work |
| **Data Is Plural** | Latest edition 2025-08-27; editions had already slowed (May, July, August 2025). No notice of a pause or an ending | **[checked]** (its RSS feed) | Submit (5 minutes) but don't count on it. Its place in pip-18 week 2 goes to TidyTuesday |
| **TidyTuesday dataset proposal** | It takes datasets by issue or pull request, with a cleaning script that produces CSVs small enough to host on GitHub. It asks for an issue first if no issue exists yet | **[checked]** | Yes. The affordability or industry table, cut to CSV, fits. This reaches #rstats on its own |
| **NICAR-L** | You subscribe by emailing listserv@lists.missouri.edu. I didn't find posting rules | **[checked]** subscribing, **unverified** posting rules | Yes, as planned. Subscribe now and read it for a week before posting |
| **r/dataisbeautiful** | [OC] posts must name the data source and tool in the first top-level comment. The self-promotion rule (90% of your history organic) dates from 2017 | **[checked]**, partly outdated | Occasionally, with your best single chart; check the sidebar first |
| **MotherDuck DuckDB Ecosystem newsletter** | Still monthly (December 2026 issue), with a community spotlight. The only submission address I found dates from 2023 | **[checked]** newsletter, **unverified** submission route | Yes, once the panel is out. Post in their Slack first |
| **The Overhead Wire** (daily urban news digest) | Paid daily digest that combs 1,500+ articles a day; I found no submission form | **[checked]**, no route found | Don't pitch. A good NY piece may get picked up on its own [opinion] |
| **Guest posts and cross-posts** with similar Substacks (state policy, urbanism, housing) | Common Substack advice: a few relationships with writers who serve similar readers beat months alone | **[weak source]** | Later, once you have 2–3 pieces in a row. Offer a chart or a short guest piece, not a swap |
| **Local NY outlets** (regional papers, nonprofit newsrooms) | Not researched | **[opinion]** | When Growth publishes: one short email with one chart about their region. Your call (Decisions) |

## 4. How the streams feed each other

```
NY piece (Substack) ──▶ 2–3 Chart a Day posts that week, each linking the piece ──▶ NY subreddits and local outlets
      ▲                                                                                    │
      │                                                                                    ▼
Panel release ──▶ national Chart a Day posts made from the panel, each crediting the DOI ──▶ subscribers
      │
      └──▶ NICAR-L, DuckDB, TidyTuesday ──▶ data people who follow for releases
```

- **The NY series is the subscriber engine** because it's serial: a reader who likes Albany Part 1 has a reason to wait for Part 2 [opinion]. Each piece gets its 2–3 charts in its own week (pip-42 already plans this).
- **Chart a Day keeps the panel in circulation.** When a national chart comes from the panel, its caption ends "Data: free Metro & Micro Panel" plus the DOI. Every chart then advertises the dataset without a separate post.
- **The panel brings data people,** and some of them subscribe for the next release. Panel releases go on Substack too, as short posts.
- **A monthly chart roundup on Substack** ("this month's charts, and what they add up to") gives the list something regular between long pieces [opinion].

**Does the launch's timing change?** Partly.

- **Don't hold** NICAR-L, the DuckDB communities, TidyTuesday or the Cloud-Native Geospatial Forum. Their reach doesn't depend on your followers, and holding them costs momentum.
- **Avoid the holiday week.** Lists and forums are quiet from December 24 to January 2 [opinion]. Publish the Substack article in the week of January 5.
- **Move the X thread back** to the week of January 19 or later. Thread reach on X depends heavily on the account behind it [opinion]. Three weeks of charts first gives it a profile worth landing on, and gives NICAR replies a chance to sharpen the thread.
- **Each channel gets only one launch.** You can't reintroduce a dataset to NICAR-L. So the order matters more than the date: lead with the channels most likely to give you documentation feedback (NICAR-L), then the broader ones.

## 5. What to measure, and when

Keep it manual: one row a week in a log file. The engagement log task (pip-43) can come later; a CSV or a markdown table is enough to begin with.

**Weekly row (Friday, 10 minutes):** posts shipped against plan · Substack subscribers (total, and new ones by source from Substack's dashboard) · X and Bluesky followers · best post of the week (likes, reposts, replies, link clicks) · replies made to target accounts · panel: Zenodo views and downloads, GitHub stars and traffic.

| Checkpoint | Question | What counts as working |
|---|---|---|
| **Week 4** (around January 30) | Did the routine hold? | 12 charts posted, the article and NICAR-L out, the log filled every week. These are habit measures; audience numbers at week 4 mean little [opinion] |
| **Week 8** | Where do readers come from? | Substack's sources show which channel brings subscribers. X and Bluesky compared on identical posts. Drop or cut back whichever does clearly worse |
| **Week 12** (around March 27) | Is it growing? | Targets kept as a measuring stick (decision 9): +75 Substack subscribers, one stranger using or citing the panel, two or more replies or reposts from target accounts. Missing them means changing the channel mix, not posting more, and the review also weighs quality and whether the routine is sustainable |

**Records gap:** [STATUS.md](../STATUS.md) and pip-44 say no Chart a Day chart has been posted, but about 10 are on X. Resolved 2026-12-28 (decision 3): there were 12, and none count; the Phase 1 count starts the week of Jan 5.

## 6. Who to follow and reply to

Two lists, one per platform. They are for **reading and replying**, the 15 minutes a day in the routine. Follows are a side effect. Reply where you have something to add, ideally a chart; never just a link to your own post.

### X: the reply list

Make it a **private** list on X (Lists → New list → Private) named *Reply targets*. Private lists don't notify anyone, so you can build it now. Then add the list as a pinned tab so the daily replies take one tap. Following these accounts is separate: follow them from week 1, once your profile has posts.

I picked these from memory on 2026-12-29 and couldn't check them, because X blocks automated reads. **Confirm each handle as you add it, and skip anyone who hasn't posted in the past month.** Several economists have moved most of their posting to Bluesky; that's where the second list picks them up. **Reply first** marks the 10 where a reply with a chart fits best.

| Account | Handle | Why | Priority |
|---|---|---|---|
| **Urban economics and housing policy** | | | |
| Jenny Schuetz (Brookings, housing) | @jenny_schuetz | Housing supply and affordability; the core of the primary audience | Reply first |
| Salim Furth (Mercatus, housing and land use) | @SalimFurth | Zoning and supply, posts data often | Reply first |
| M. Nolan Gray (California YIMBY, *Arbitrary Lines*) | @mnolangray | Land use; large urbanist following | |
| Alex Armlovich (Niskanen, housing) | @aarmlovi | Housing policy, a lot of New York | Reply first |
| Kevin Erdmann (housing shortage) | @KevinErdmann | Metro-level housing data, replies to charts | Reply first |
| Jed Kolko (economist, metro and housing data) | @JedKolko | Metro migration and housing charts; the closest fit to your work | Reply first |
| Adam Ozimek (EIG) | @ModeledBehavior | Place-based economics, remote work and migration | |
| Lyman Stone (demographer) | @lymanstoneky | Population and migration | |
| Richard Florida (urbanist) | @Richard_Florida | Metro rankings, a large audience | |
| Aaron Renn (Urbanophile) | @aaronrenn | Rust Belt and Midwest metros; close to upstate NY | |
| Jerusalem Demsas (*The Atlantic*, housing) | @JerusalemDemsas | Housing journalism, a large audience | |
| Henry Grabar (*Slate*, cities) | @HenryGrabar | Cities and transport | |
| Market Urbanism | @MarketUrbanism | Urbanist community account | |
| **Housing market data** | | | |
| Bill McBride (Calculated Risk) | @calculatedrisk | Daily housing data, read by economists | |
| Jay Parsons (rental market) | @jayparsons | Rents by metro, replies to charts | Reply first |
| Lance Lambert (ResiClub) | @NewsLambert | Metro housing market maps, every day | Reply first |
| **Data, demography and charts** | | | |
| Kyle Walker (tidycensus) | @kyle_e_walker | Census and metro data in R; overlaps with the panel | Reply first |
| John Burn-Murdoch (*FT*) | @jburnmurdoch | Data journalism, large chart audience | |
| Andrew Van Dam (*Washington Post*, Department of Data) | @andrewvandam | Takes reader data questions | |
| Emily Badger (*NYT* Upshot, cities) | @emilymbadger | Cities and housing at the Upshot | |
| **New York State** | | | |
| Empire Center | @EmpireCenter | NY population loss and fiscal policy; Growth's natural audience | Reply first |
| Ken Girardin (Empire Center) | @KenGirardin | NY data, out-migration | Reply first |
| Rockefeller Institute of Government | @RockefellerInst | SUNY's policy institute, upstate research | |
| Citizens Budget Commission | @cbcny | NY State and City budgets | |
| Center for an Urban Future | @nycfuture | NYC economy | |
| NYU Furman Center | @FurmanCenterNYU | NYC housing data | |
| Open New York | @OpenNYForAll | NY housing advocacy | |
| New York Fed | @NewYorkFed | Regional economy research | |
| **Institutions (read, rarely reply)** | | | |
| Economic Innovation Group | @InnovateEconomy | Distressed communities, place-based policy | |
| Brookings Metro | @BrookingsMetro | Metro research | |

That's 30 accounts. Add the people you find yourself as you go; drop anyone you never reply to after a month.

### Bluesky: follows, feeds and a list

**Wait until the profile has a pinned post and 2–3 charts** (the week of Jan 5): each follow notifies the account's owner, and an empty profile looks like spam. Then follow in batches, a pack or two a day.

| What | Where | How |
|---|---|---|
| **Economic policy starter packs** | [blueskystarterpack.com/economic-policy](https://blueskystarterpack.com/economic-policy) | Open a pack, look through who's in it, then **Follow all**. Start with one urban or housing pack |
| **Urban politics starter packs** | [blueskystarterpack.com/urban-politics](https://blueskystarterpack.com/urban-politics) | Same. Pick the urbanism or housing pack, not the general politics ones |
| **Economists' guide to Bluesky** | [Aaron Sojourner's guide](https://aaronsojourner.org/for-bluesky-curious-econ-lovers/) | Links several econ packs and feeds. Use it to choose packs |
| **RePEc housing and real estate economists** | [ideas.repec.org/i/eblueskyhre.html](https://ideas.repec.org/i/eblueskyhre.html) | A web page listing accounts, not a pack. Follow one by one, keeping those close to your topics |
| **The X reply list, again** | the table above | Search each name on Bluesky; many have moved there. Follow the ones who post |
| **Feeds to pin** (any time; pinning notifies nobody) | Feeds tab → search | Try "rstats", "dataviz", "urbanism", "econ". Pin those that stay on topic |

**Reply list on Bluesky:** once you follow a few hundred accounts, the Following feed gets busy. Make a list (Lists → New list) of your 15–20 best reply targets and pin it as a feed. Bluesky lists are public, so give it a neutral name such as *Urban econ & housing*.

**Trim after a week:** "Follow all" brings in accounts that are off-topic. Unfollow them, so your feed matches what you reply to.

## Weekly routine (about 3 hours)

| When | What | Time |
|---|---|---|
| **Sunday** | Finish 3 charts and their copy for the week; draft each one as a Substack Note | 60–90 min |
| **Mon / Wed / Thu, 8:30 am ET** | Post the chart to X and Bluesky, then the Note | 10 min each |
| **Weekdays** | Reply on 2–3 posts from your list, with a chart where you have one | 15 min, on your phone |
| **Friday** | Log the week's row | 10 min |
| **Monthly** | Chart roundup on Substack, or the NY or panel piece that month brings | as it comes |

The writing for Growth and the next pieces sits outside this budget.

## First six weeks

| Week | Actions |
|---|---|
| **0: Dec 28 – Jan 3** (holiday, setup only) | Final X bio, under Dan's own name, with a pinned post linking Substack. Create the Bluesky account with the same bio (a guided setup, pip-41). Review the ~10 live X posts: keep them or clear them and start fresh (pip-87). Substack about page and welcome email. Pick the starter packs and RePEc accounts to follow ([section 6](#6-who-to-follow-and-reply-to)), but don't follow yet: each follow notifies the owner, who will check the profile. Build the private X reply list from [section 6](#6-who-to-follow-and-reply-to); nobody is notified. Log whichever X posts are kept. Subscribe to NICAR-L; join DuckDB Discord and MotherDuck Slack (read only). Batch the first 3 charts |
| **1: Jan 5** | Publish the panel article on Substack (pip-18 AC 1), early in the week. 3 charts, one from the article. Once the pinned post and the first 2–3 charts are up, follow from the starter packs in batches over the week (pip-89). Start daily replies and Notes |
| **2: Jan 12** | NICAR-L post (AC 3). Open a TidyTuesday issue proposing a panel table (AC 2, pip-91). 3 charts |
| **3: Jan 19** | X thread, and the same thread on Bluesky (AC 4, first half). Quickstart post in DuckDB Discord's show-and-tell on a different day. 3 charts |
| **4: Jan 26** | NY round: 3 charts from the Series Intro and Albany Part 1 (pip-42), with one post to the matching NY subreddit linking the piece. **Checkpoint 1** |
| **5: Feb 2** | Write the crosswalk and Parquet piece, then post it to the Cloud-Native Geospatial Forum (AC 4, second half). Ask in MotherDuck Slack about the newsletter spotlight. First monthly roundup. 3 charts |
| **6: Feb 9** | LinkedIn post if a usage story exists yet (AC 6). Recommend 3–5 Substacks. Review the log: which posts and sources worked. 3 charts. When Growth publishes, whatever the week, it gets 3 charts, an NY subreddit post and one local outlet email |

## Decisions (settled 2026-12-28)

All ten answered by Dan on 2026-12-28.

| # | Question | Decision |
|---|---|---|
| 1 | **Cadence and name** | **Three charts a week** (Mon, Wed, Thu at 8:30 am ET, set 2026-12-29 in pip-41) is "on cadence" for the Phase 1 exit, as a starting goal. The stream is renamed **Chart of the Day**; the names are internal |
| 2 | **Bluesky** | **Start now**, cross-posting every chart alongside X. Account setup is a guided walkthrough with Claude (pip-41); follows come from accounts first (starter packs, the RePEc list), feeds and hashtags second (pip-89) |
| 3 | **The ~10 X posts** | **Reviewed and started over** (2026-12-28). There were 12 posts from Jul–Aug 2026, with 4–8 views each, internal table names in the footers and data one year behind. Dan deleted 8 and left one up as history; three charts return refreshed through the queue (pip-87). **None count**: the Phase 1 total starts at 0 the week of Jan 5 |
| 4 | **Launch order** | **Accepted** for the panel launch: Substack article the week of Jan 5, NICAR-L Jan 12, X and Bluesky thread the week of Jan 19 or later |
| 5 | **Data Is Plural** | **Dropped**, since it has stopped publishing. The TidyTuesday proposal (pip-91) replaces pip-18 AC 2 |
| 6 | **Account voice** | **Post as Dan**, under his own name, with Patterns in Place in the bio |
| 7 | **New York outreach** | **Yes**, Dan posts in local subreddits and emails local outlets himself. He needs a list of places and a short guide on finding more (pip-94) |
| 8 | **Time budget** | **About 3 hours a week** of distribution, on top of the writing, is fair |
| 9 | **Week 12 targets** | **Kept as a measuring stick, not a verdict.** Dan finds them aggressive, and the project isn't only about growing a readership: the checkpoints should also weigh quality, the panel's use and whether the routine is sustainable |
| 10 | **Monthly roundup** | **Yes**, added as a Substack format (pip-96) |

## Follow-ups

- Done: the routine and the six weeks are Backlog tasks in milestone m-14 (pip-86 to pip-96), folded into pip-41, pip-18 and pip-88 where they overlap.
- [OUTREACH_TRACKER.md](OUTREACH_TRACKER.md) is keyed to assets that aren't coming soon (AI-1, A1, Stoop). Re-key it to what exists (the panel, the NY pieces, Chart a Day) when it's next used.
- Done 2026-12-28: [PUBLISHING.md](PUBLISHING.md)'s stream table and the [roadmap](../ROADMAP.md)'s Phase 1 exit name the cadence and platforms.

## Sources (checked 2026-12-24)

- Data Is Plural: [homepage](https://www.data-is-plural.com/), [archive](https://www.data-is-plural.com/archive/), [RSS feed](https://data-is-plural.github.io/newsletter-archive/feeds/dip.rss) (latest item 2025-08-27)
- TidyTuesday: [pull request instructions](https://rfordatascience.github.io/tidytuesday/pr_instructions.html), [CONTRIBUTING.md](https://www.github.com/rfordatascience/tidytuesday/blob/master/CONTRIBUTING.md), [tidytuesdayR curation vignette](https://cloud.r-project.org/web/packages/tidytuesdayR/vignettes/curating.html)
- NICAR-L: [IRE listservs](https://ire.org/resources/listservs)
- MotherDuck: [DuckDB Ecosystem Newsletter, December 2026](https://motherduck.com/blog/duckdb-ecosystem-newsletter-december-2026.md)
- r/dataisbeautiful: [Wikipedia summary of rules](https://en.wikipedia.org/wiki/R/dataisbeautiful), [why posts get removed (2016)](https://www.randalolson.com/2016/03/18/why-posts-get-removed-from-rdataisbeautiful/)
- Journalists on Bluesky vs X: [MM+M on the Fire on the Hill study](https://www.mmm-online.com/news/journalists-more-active-on-bluesky-than-x-report-reveals/); usage estimates: [Bluesky vs X user counts](https://getbluepilot.com/blog/bluesky-user-count-vs-x), [Bluesky statistics 2026](https://www.instantpress.co/blog/bluesky-statistics-2026) (both weak sources)
- Urbanists and economists on Bluesky: [Planning magazine, Feb 2025](https://planning.org/planning/2025/feb/what-makes-bluesky-the-new-it-space-for-urbanists/), [Aaron Sojourner's guide for economists](https://aaronsojourner.org/for-bluesky-curious-econ-lovers/), [RePEc housing and real estate economists on Bluesky](https://ideas.repec.org/i/eblueskyhre.html), [economic policy starter packs](https://blueskystarterpack.com/economic-policy), [urban politics starter packs](https://blueskystarterpack.com/urban-politics)
- Substack growth (weak sources): [Eden growth strategy](https://eden.so/blog/substack-growth-strategy/), [WriteStack first 100](https://www.writestack.io/blog/first-100-substack-subscribers), [Notes as growth lever](https://wanderwealth.substack.com/p/whats-the-1-way-to-grow-on-substack), [growing without going viral](https://carrieloranger.com/post/grow-substack-newsletter-2026-without-viral)
- Viz reach: [Virostatiq on publishing visualizations](http://virostatiq.com/publish-data-visualizations-reach-desired-audience/)
- The Overhead Wire: [about](https://theoverheadwire.substack.com/about)
