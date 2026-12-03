# Killer hooks + scripts that keep people watching

Use this for **every new script**. It comes from 25 cryothum transcripts with play and save counts (Apify,
`fe/research/hooks-2026-12-02/transcripts.json` in the project), our own 4 videos, and 2026 retention guides. The
retention guides' numbers are mostly unverified blog data. Use them as rules of thumb and check our own TikTok
analytics, especially the retention graph and where people swipe away.

## 0. House rules from our own analytics (2026-12-03). These override anything below.
Our first 5 videos (~70 s each) all stalled under 300 views. TikTok analytics: **average watch time 8.6 s, 5% watched
to the end**, traffic from For You, audience USA + UK. So distribution was fine; people left around second 9.
**Goal: raise the average watch time from ~9 s to 15 s or more.**

### Rule 1. Every hook is "poor man vs rich man"
Every new video opens with a poor man / rich man contrast: what a poor man does vs what a rich man does with the
same thing. Two short sentences, 9–15 words in all, the rich man's move should sound surprising or backwards.
- **Template:** "A poor man [does the normal thing]. A rich man [does the surprising thing]."
- **Variant (result first):** "A poor man [normal thing] and [bad result]. A rich man [surprising thing]."
- Examples (the maths behind each is in our scripts or needs checking in Python before use):
  - "A poor man pays the card's minimum. A rich man pays the same amount every month." (ep07 idea)
  - "A poor man gets a raise and upgrades. A rich man gets a raise and changes nothing." (Raise Trap)
  - "A poor man saves what's left. A rich man spends what's left." (pay yourself first)
  - "A poor man invests the most. A rich man starts first." (Quit at 35)
- The scoring table in §2 still applies (keep 10/12+), and the frame-0 picture shows the two men side by side
  (grey pawn = poor, glowing pawn = rich), with the pill `POOR MAN` / `RICH MAN`.

### Rule 2. No slow middle
The hook goes **straight into the story**. Drop the "Most people believe… And that sounds fair…" belief beat at the
start (§4): it is where viewers left. A **new number every 3–4 seconds** from the hook to the payoff.

### Rule 3. Big word-by-word captions
Big captions in the **middle of the screen**, a few words at a time, the spoken word highlighted, synced to
`words.json`. Many people scroll with the sound off. This replaces the old "no captions" rule (STYLE_BIBLE §1).
Pills and labels stay, but must not collide with the caption band.

### Rule 4. A faster start
In the **first 3 seconds the picture changes on every phrase** (a new prop, a pill swap, a number landing, a camera
punch): no calm establishing shot.

### Rule 5. Use a proven viral format (research 2026-12-03, `fe/research/viral-2026-12-03/FINDINGS.md`; 10 hook templates + script skeletons: `HOOK_BANK.md` in the same folder)
300 poor-vs-rich money TikToks, 105 transcripts. Median length 71.5 s, 3.07 words/s.
- **Default: "How poor vs rich people [do one everyday thing]"** (@virtuososnetwork 1.9M / 1.7M, channel median 719K;
  @delta.finance1 1.0M). This is the "poor man vs rich man" hook in its best-tested form.
  1. **Line 1 = the title:** "How poor versus rich people buy a car."
     - Number-twist variant: "A poor guy mows 12 lawns a day. A rich guy mows 8. But the rich guy makes more. How?"
  2. **The same person on both sides:** same job, same object ("They care for older people too"). Only one decision
     differs.
  3. **The poor side as a story** of small believable steps, with a number in almost every sentence.
  4. **The turn:** "Here's what a rich person does with the same [thing]."
  5. **The rich side counted:** "First… Second… Third…". Each count is a re-hook.
  6. **Plain words:** define every finance word ("A credit union is like a bank owned by its savers") and use one
     everyday picture ("a pizza with eight slices; the bank eats seven").
  7. **Close:** "Poor people [X]. Rich people [Y]. Same [thing], opposite [question/result]."
- **Other proven formats:**
  - **Verdict list:** "Rich or broke?", with an item and a one-word verdict every 2–3 s. 5.5M plays, 2.2K comments;
    make it a "Part 1/2" series.
  - **Contrarian claim:** "A lot of people aren't gonna like this one…" or "Only broke people buy X. Here's why."
  - **Numbered lessons:** "these five lessons", which gets the most saves (151K).
- **Look:**
  - Split screen: POOR left (grey pawn), RICH right (glowing pawn, the same pawn), a dashed line in the middle.
  - A **title pinned at the top** for the whole video.
  - Captions in the middle.
- **Caption:** end with a question: "Which one are you? 👇".
- A **famous investor's name** is a hook on its own (Dalio, Pabrai and Eisman clips: 1.3–1.8M). Use the name and
  documented facts only.

## 1. What the data says

### Hook types, ranked by plays (cryothum, 25 videos)
| Type | Example (their hook) | Plays |
|---|---|---|
| **Superlative person + wrong outcome** | "Student who fails the most will end up making the most money." | 4.2M |
| | "The smartest person you know is probably broke, and the reason why explains almost everything about money." | 2.3M |
| **"The more X, the less Y" / number inversion** | "The more you chase money, the harder it becomes to understand how it's made." | 2.8M |
| | "First $10,000 is way harder than the next $100,000." | 1.6M |
| **Formula promise** | "Surround yourself with two millionaires, and you will become the third." | 1.3M |
| **"If you [secret feeling], it's because [flattering reason]"** | "If nobody in your family is rich, it's because you're supposed to be the first one." | 832K |
| **Contrarian advice ("might be")** | "Trying to save money might be the reason you're not making more." | 549K |
| **Abstract "the most dangerous/frustrating thing about X"** | "Most frustrating part of success is that you never know when your breakthrough will come." | 230K |

- **The top 4 videos all put two opposite things in one line**, around a person you can picture or a dollar figure.
  Abstract "the thing about success" hooks are at the bottom (230K–397K).
- **Length:** 5–17 words, median 13, about 4 s of voice at 2.9 words/s. None used a question. None started with "So",
  "Hey", "Did you know" or "In this video".
- **Reach vs. saves:** the biggest hooks get the lowest save rate (1.7–2.7%). Videos with a strong principle line get
  5–6% (for example "chase money" at 5.6% and "don't need to invent" at 6.0%). **The hook buys the views. The principle
  line buys the saves.** Every script needs both.

### Where the turns sit (share of the script, median over 25 transcripts)
| Device | In how many | Where |
|---|---|---|
| "Imagine…" / "Think about…" story starts | 16/25 | ~30% |
| First "But…" turn | 20/25 | ~39% |
| "Now imagine…" / "two people" / "the first one…" comparison | 8/25 | ~44% |
| "This happens because…" / "That's why…" (**the payoff of the hook's why**) | 17/25 | ~64% |
| "Of course…" concession | 11/25 | ~80% |
| Last line starts "Because…" and mirrors the hook | most | 95–100% |

So the shape is: **paradox → belief → turn → picture → reason → concession → principle → mirror.** The hook's "why"
is held back until about two-thirds of the way through. That delay is what keeps people watching.

## 2. The killer hook

### The formula
**[a person the viewer can picture, or a $ figure] + [a superlative or "the more…"] + [an outcome that sounds
wrong]**, with an optional **open-loop tail** ("…and the reason is hiding in their driveway").

Templates:
1. **The [most/-est] [person you know] is probably [opposite outcome].**
   "The richest person on your street is probably driving the oldest car."
2. **The more you [good thing], the [less/harder] [result].**
   "The more your paycheck grows, the less of it you get to keep."
3. **[Small number] beats [big number].**
   "The person who stopped investing at 35 ends up richer than the one who never stopped."
4. **[Common good habit] is the reason you [bad result].**
   "Paying every bill on time is the reason you're always paid last."
5. **If you [private feeling], it's because [flattering reason].**
   Use it rarely. It works on mindset topics, not money maths.

### Rules
- **9–15 words** (hard limit 17), one sentence, about 3–5 s. Shorten it until removing one more word breaks it.
- **The first 3 words must already mean something:** "The richest person…", "Your first raise…". Never open with
  "So", "Hey", "Did you know", "Let me tell you", "Here are 3", "In this video", "How to", or a question.
- **Two opposite things in the same line**: richest/oldest car, fails/most money, responsible/paid last.
- **A specific person or number.** "The smartest person you know" beats "smart people". "$10,000" beats "money".
- **It must sound wrong but be defensible.** Use "probably", "often" or "usually" so it stays honest. Check any
  number in Python before using it.
- **It must be picturable at frame 0 with the sound off.** If you can't draw the hook as two opposite props, rewrite it.
- **Triple lock (0–1 s):** the voice, the on-screen pill and the frame-0 picture must all say the same paradox.
  - **Voice:** the hook sentence, starting at 0.00 s.
  - **Pill:** the two opposite words (`MOST RAISES` → `NEVER RICHER`), swapped with `K.swapPill`.
  - **Picture:** already moving, already showing the answer: the full jar next to the empty one, the old car next to
    the mansion. A big number counting.

### Score every hook (pick 3 variants, keep the best; need 10/12)
| Test | 0 | 1 | 2 |
|---|---|---|---|
| Contradiction | none | mild | two clear opposites |
| Concrete | abstract ("success") | a type of person | a person you know, or a $ figure |
| About me | about others | "people" | "you" / "your" / "someone you know" |
| Open loop | answered in the line | partly | the "why" is missing and only the video gives it |
| Short | > 17 words | 16–17 | ≤ 15, meaning in the first 3 words |
| Picturable | can't draw it | needs words | two props show it sound-off |

### Our hooks, re-scored (learning only; the finished videos stay as they are)
| Video | Hook | Score | Stronger version for next time |
|---|---|---|---|
| 01 Hardest Worker | "The hardest worker you know is probably getting paid for the wrong thing." (13 w) | 10 | "The hardest worker you know is probably the one who will never get rich from it." (vaguer "wrong thing" → a clear outcome) |
| 02 Oldest Car | "The richest person on your street is probably driving the oldest car." (12 w) | **12** | The model hook: person you know + superlative + opposite + picturable. |
| 03 Raise Trap | "The person who gets the most raises is often the one who never gets richer, and the reason is hiding in their driveway." (23 w) | 8 | "The coworker with the most raises is usually the one who never gets richer." (15 w; the driveway tail can be a pill instead) |
| 04 Paid Last | "The most responsible person you know is paying everyone except themselves." (11 w) | 10 | "The person who pays every bill on time is usually the last one who gets paid." (more picturable: a queue) |
| 05 Quit at 35 | "Your friend who quit investing at thirty-five could still retire richer than you." (13 w) | 12 | "She stopped investing at 35. She still retired richer than him." (no hedge, the twist lands by second 2) |

### From 12/12 to amazing (lessons from ep06, 2026-12-03)
The score is a floor, not the goal. A 12/12 hook can still be slow. Three extra checks:
- **Twist by second 2.** The surprising half must be heard within ~6 words. "Your friend who quit investing at
  thirty-five…" spends 7 words on set-up before anything is surprising.
- **No hedge when telling a story.** "could still", "might", "probably" are for claims about the viewer. In a story
  (past tense, "She stopped… She still retired richer") the fact is the fact, so drop the hedge.
- **Two short sentences beat one long one.** "Same card. Same first payment. She's free in five years. You'll need
  nineteen." Each fragment is a beat the picture can hit (pill swap, counter, stamp).
- **Lead with the number when the number is the shock.** "$24,000 beat $72,000." works without any context.
- Read it aloud: if the voice has to breathe before the twist, cut words.

## 3. Hook bank (original; maths checked 2026-12-03 at 7%/yr monthly unless noted)
| # | Hook | Topic | Picture at frame 0 | Proof |
|---|---|---|---|---|
| 1 | "The person who stopped investing at 35 ends up richer than the one who never stopped." | start early | two jars; the small early one is bigger | $200/mo 25→35, then nothing: **$280,968** at 65. $200/mo 35→65: **$243,994**. Paid in $24K vs $72K. |
| 2 | "A $5,000 credit card paid at the minimum takes almost 20 years to clear." | minimum payments | a 20-year calendar wall | 22% APR, minimum = interest + 1% (floor $25): **230 months, $8,100 interest**. |
| 3 | "The more your paycheck grows, the less of it you get to keep." | lifestyle creep (2nd angle) | salary bar grows, kept bar shrinks | illustration; reuse ep04 numbers or new ones |
| 4 | "A $5 coffee isn't what's keeping you broke. A $500 car payment is." | big vs small leaks | tiny cup vs giant car | $500/mo for 5 yrs invested, then 5 more yrs: **$50,746** |
| 5 | "The subscriptions you forgot about are quietly costing you a used car." | subscriptions | car built from app icons | $50/mo for 10 yrs invested: **$8,654** |
| 6 | "The richest person in your family is probably the one who looks the poorest." | stealth wealth | plain jacket, glowing jar | story, no maths |
| 7 | "Your savings account is the safest way to slowly lose money." | inflation | jar slowly shrinking | check that year's savings rate vs inflation first |
| 8 | "The friend who never upgrades their phone is usually the one who retires first." | small upgrades | cracked phone vs new phones | build the maths per script |
| 9 | "Two people earn the same salary. One can retire at 45. The other never can." | savings rate | two timelines | savings-rate maths, check in Python |
| 10 | "Getting a bonus is the fastest way to stay exactly where you are." | windfalls | bonus check → new TV | illustration |

## 4. The retention script (190–210 words, about 70 s)
**Core idea:** every sentence must raise a question the next sentence answers, and the hook's big "why" is answered
only at about 65%. Link sentences with **But / So / Because / Which means / Until**, never "and then", "also",
"another thing" or "additionally". A list of tips loses people. A chain of causes keeps them.

| Time | Words | Beat | Retention device |
|---|---|---|---|
| 0–4 s | 10–15 | **Hook** | Opens **loop A** (why is the opposite true?). Triple lock. |
| 4–8 s | ~12 | **Belief**: "Most people believe…" | The viewer nods: "yes, that's me". |
| 8–13 s | ~15 | **Grant it**: "And that's true / it makes sense…" | Builds trust before the turn. |
| 13–17 s | ~10 | **Turn**: "But look at…" / "But here's what nobody sees…" | **Re-hook 1.** Name the hidden thing without explaining it. |
| 17–27 s | ~30 | **Two people / Imagine**: same job, same pay… | Opens **loop B**: hint at the gap ("twenty years later, only one of them has anything to show for it"). |
| 27–40 s | ~35 | **The story in steps**: year 1, year 5, "for years nobody can tell them apart" | **Re-hook 2** around 30 s: a time jump, "Now watch the second one", or a number appears. |
| 40–48 s | ~25 | **The number reveal** (count-up) | Closes **loop B** at ~65–70%. The biggest visual moment: counter + swell. |
| 48–55 s | ~20 | **"This happens because…"** | Closes **loop A**: the reason. One plain cause, not three. |
| 55–60 s | ~12 | **"Of course…"** concession | Defuses "but what about…" comments and keeps sceptics watching. |
| 60–65 s | ≤ 12 | **Principle line** | The line people save and repeat (antithesis or repetition): "Pay yourself first, or you'll always be paid last." |
| 65–70 s | ~12 | **Mirror close** | Echoes the hook's words; the final frame answers frame 0. Ending right after the payoff makes TikTok loop it, and a mirror ending earns the rewatch. |

### Sentence rules
- **Re-hook every 25–35 words (8–12 s):** a "But" turn, a time jump, a new number, or "Now watch…". Never go more
  than 35 words without one.
- **6–14 words per sentence, one idea each.** Vary the length; put a 3–5-word punch after a long sentence ("And you?
  You get what's left.").
- **Concrete every time.** Each abstract sentence is followed by a picture sentence: "Spending follows income." → "A
  newer car. A bigger apartment. Bigger bills."
- **Hold the number back.** Tease it ("six figures"), show it once at the reveal, and count it up on screen. Never
  give the final number in the first half.
- **Say "you" at least every 3 sentences** once the story is told; the viewer must feel it is about them.
- **Cut:** throat-clearing, definitions, "basically", stacked examples (pick one), and any sentence that only repeats
  the one before.
- **No call to action in the middle.** Nothing after the mirror line except, at most, one short follow line if the
  user asks for one.

### The swipe test (do it before generating the voice)
Write the script one sentence per line. After each line, write the question the viewer now has:

```
The most responsible person you know is paying everyone except themselves.   → Who? How?
Most people believe being good with money means paying every bill on time.  → Isn't that right?
...
```

- If a line raises **no** new question and isn't one of the last two, cut it or add a turn.
- If two lines in a row answer questions without opening one, add a "But…" or a time jump.
- Read it aloud at 2.9 words/s. Anywhere you'd reach for your phone, the viewer swipes there.

## 5. Make the picture do the same job
Retention is also visual (PLAYBOOK §1–3):
- **A new visual event every 1.2–1.5 s**, scenes 2.4–4.5 s, no still frames.
- **Put a camera seam on every turn word** ("But", "Imagine", "Twenty years later") so the eye feels the re-hook.
- **The number reveal gets the biggest moment:** a counter roll, a swell or chime, a glow. Use the "vs" layout (dim
  loser, glowing winner), the same contrast as the thumbnail.
- **The final frame mirrors frame 0** (same props, answer revealed), so the loop back to the start feels seamless.

## 6. Checklist before the voice is generated
- [ ] 3 hook variants scored with the table in §2; the winner has 10/12 or more.
- [ ] The hook is 9–15 words, with no question and no weak opener.
- [ ] Frame 0, the pill and the voice say the same paradox.
- [ ] Loop A (why) closes at about 65%; loop B (the number) closes at about 60–70%.
- [ ] A re-hook every 25–35 words; the sentences are linked with But/So/Because.
- [ ] One concrete story with real numbers, checked in Python.
- [ ] "Of course" concession, a principle line of 12 words or fewer, and a mirror close.
- [ ] The swipe test passes on every line; 190–210 words.
