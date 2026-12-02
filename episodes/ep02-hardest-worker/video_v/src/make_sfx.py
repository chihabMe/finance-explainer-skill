"""Writes src/sfx.json: a quiet sound on almost every visual event, each tied to a spoken word (STYLE_BIBLE §7).
usage: python -I src/make_sfx.py   (from the video folder)"""
import json, os

C = []
def c(n, w, v): C.append([n, w, v])

# scene seams: whoosh on whips and drops, a soft rise into zoom-throughs; the s11 -> s12 carry-over is silent
for w in (13, 29, 70, 94, 129, 149, 169, 191): c("whoosh-short", f"w:{w}-0.27", 0.3)
for w in (19, 55, 101, 142, 181): c("whoosh-short", f"w:{w}-0.25", 0.26); c("thud", f"w:{w}-0.05", 0.22)
for w in (47, 80, 113, 159, 199): c("rise", f"w:{w}-0.5", 0.18); c("whoosh-short", f"w:{w}-0.22", 0.22)
# s1 hook
for t in (0.5, 1.3, 2.1, 2.9, 3.6): c("tick", f"t:{t}", 0.3)
for t in (0.45, 1.35, 2.25, 3.15): c("coin-soft", f"t:{t}", 0.28)
c("click-soft", "w:1", 0.3); c("pop", "w:11-0.05", 0.45)
# s2 belief graph
for k in range(5): c("pop", f"t:{4.14 + k * 0.05:.2f}", 0.14)
c("click-soft", "w:14+0.1", 0.25); c("pop", "w:16-0.05", 0.45); c("rise", "w:17-0.1", 0.25); c("ping", "w:18+0.2", 0.3)
# s3 haul + work/pay bars
c("pop", "w:19-0.05", 0.4); c("thud", "w:19+0.15", 0.4); c("pop", "w:21-0.05", 0.35); c("thud", "w:21+0.15", 0.4)
c("click-soft", "w:26", 0.25); c("pop", "w:27", 0.3); c("ping", "w:27+0.2", 0.22)
# s4 punch clock
c("pop", "w:29-0.1", 0.3)
for w, o in ((30, .1), (32, 0), (34, 0), (37, 0), (40, 0), (42, .1), (43, .05), (44, .05), (45, .05)):
    c("click-soft", f"w:{w}+{o - 0.2:.2f}", 0.3); c("tick", f"w:{w}+{o}", 0.25); c("coin-soft", f"w:{w}+{o + 0.5:.2f}", 0.35)
c("pop", "w:38-0.05", 0.45); c("pop", "w:42", 0.35)
# s5 the deal + ceiling
c("pop", "w:47-0.13", 0.3); c("click-soft", "t:15.6", 0.2)
for k in range(6): c("tick", f"t:{15.42 + k * 0.08:.2f}", 0.2)
c("thud", "w:50+0.08", 0.55); c("stamp", "w:50+0.08", 0.35); c("pop", "w:50", 0.4); c("click-soft", "w:51", 0.25)
c("stamp", "w:53", 0.3); c("pop", "w:54", 0.25)
# s6 day dial
c("pop", "w:55-0.13", 0.3)
for k in range(12): c("tick", f"w:56+{0.05 + k * 0.2:.2f}", 0.2)
c("pop", "w:57-0.05", 0.4); c("chime", "w:60+0.25", 0.3); c("pop", "w:64-0.05", 0.35)
for j in range(8): c("whoosh-short", f"w:61+{-0.05 + j * 0.2:.2f}", 0.12); c("coin-soft", f"w:61+{0.25 + j * 0.2:.2f}", 0.22)
c("stamp", "w:67+0.05", 0.5); c("thud", "w:67+0.1", 0.35)
# s7 two cooks
c("pop", "w:72-0.05", 0.35); c("pop", "w:73-0.05", 0.35); c("pop", "w:75", 0.25); c("pop", "w:75+0.08", 0.25); c("pop", "w:77-0.05", 0.45)
for i in range(5): c("tick", f"w:77+{0.05 + i * 0.1:.2f}", 0.3)
c("stamp", "w:79", 0.35); c("sparkle", "w:79", 0.25)
# s8 kitchen
c("pop", "w:80-0.1", 0.25)
for k in range(4): c("click-soft", f"w:84+{k * 0.08:.2f}", 0.22)
c("pop", "w:87-0.05", 0.4)
for w, o in ((85, .05), (86, .1), (88, 0), (89, .1), (90, .1), (91, .1), (92, .1)):
    c("click-soft", f"w:{w}+{o}", 0.3); c("coin-soft", f"w:{w}+{o + 0.3:.2f}", 0.28)
c("ping", "w:88+0.3", 0.25); c("pop", "w:90-0.05", 0.4)
# s9 studio
c("click-soft", "w:95", 0.2); c("pop", "w:96-0.15", 0.3); c("stamp", "w:97-0.02", 0.5); c("thud", "w:97", 0.25)
c("pop", "w:98-0.05", 0.45); c("ping", "w:100", 0.3)
# s10 night views
c("pop", "t:32.0", 0.3); c("pop", "w:103+0.05", 0.35); c("rise", "w:103+0.15", 0.25)
for e in range(4): c("pop", f"w:105+{e * 0.12:.2f}", 0.18)
for k in range(9): c("sparkle" if k % 3 == 0 else "pop", f"w:104+{k * 0.33:.2f}", 0.12)
c("chime", "w:107", 0.28); c("pop", "w:110-0.1", 0.35); c("pop", "w:110+0.05", 0.4); c("chime", "w:112", 0.25)
# s11 split screen
c("pop", "t:35.6", 0.3); c("pop", "t:35.66", 0.25); c("pop", "w:113", 0.45); c("tick", "w:114-0.05", 0.3); c("tick", "w:114+0.05", 0.3)
c("pop", "w:115", 0.35); c("pop", "w:116-0.1", 0.3); c("pop", "w:116-0.02", 0.3); c("whoosh-short", "w:117+0.15", 0.15)
# s12 paid once vs keeps getting paid (opens on s11's frame)
c("thud", "w:121+0.3", 0.4); c("coin-soft", "w:121+0.3", 0.4)
c("ping", "w:124", 0.3)
for j in range(12): c("pop", f"w:125+{j * 0.1:.2f}", 0.18); c("coin-soft", f"w:125+{j * 0.1 + 0.34:.2f}", 0.16)
# s13 hourglass vs copy machine
c("pop", "t:42.15", 0.3); c("pop", "t:42.2", 0.25)
c("stamp", "w:131", 0.4); c("pop", "w:133", 0.4); c("click-soft", "w:135", 0.3); c("ping", "w:135+0.1", 0.25)
c("pop", "w:137+0.05", 0.45); c("whoosh-short", "w:138-0.2", 0.2); c("thud", "w:138+0.1", 0.25)
for j in range(7): c("click-soft", f"w:138+{0.15 + j * 0.2:.2f}", 0.22); c("tick", f"w:138+{0.2 + j * 0.2:.2f}", 0.18)
# s14 effort: shove after shove up the slope, the energy drains
c("pop", "w:142-0.05", 0.4); c("pop", "w:142+0.1", 0.3)
for o in (0.17, 0.57, 0.97, 1.37, 1.77): c("thud", f"w:142+{o}", 0.3); c("tick", f"w:142+{o + 0.03:.2f}", 0.2)
c("pop", "w:144-0.05", 0.4); c("ping", "w:148", 0.3)
# s15 leverage: the hero drops on the plank, the boulder launches and pays again and again
c("pop", "w:149-0.05", 0.4); c("whoosh-short", "w:150-0.1", 0.2); c("thud", "w:150+0.26", 0.55); c("pop", "w:151-0.05", 0.4)
for w in ("w:150+0.46", "w:153", "w:155", "w:156+0.1", "w:157+0.15"): c("coin-soft", w, 0.35); c("pop", w, 0.15)
# s16 busy vs rich
for k in range(6): c("tick", f"w:159+{k * 0.12:.2f}", 0.12)
for k in range(5): c("whoosh-short", f"w:160+{k * 0.27:.2f}", 0.07)
c("pop", "w:162-0.05", 0.45)
for q in range(10): c("coin-soft", f"w:162+{q * 0.2:.2f}", 0.14)
c("pop", "w:168-0.05", 0.45); c("thud", "w:168", 0.3)
# s17 same hours, paid more than once (scoreboards)
c("pop", "w:169-0.09", 0.3); c("pop", "w:169-0.03", 0.3); c("pop", "w:170-0.05", 0.4)
for h in range(8): c("tick", f"w:170+{0.05 + (h + 1) * 0.08:.2f}", 0.2)
c("coin-soft", "w:172+0.12", 0.35); c("stamp", "w:172+0.2", 0.3)
for m in range(6): c("pop", f"w:173+{m * 0.08:.2f}", 0.16)
for l in range(6): c("whoosh-short", f"w:175+{l * 0.07:.2f}", 0.06)
c("pop", "w:178-0.05", 0.4); c("sparkle", "w:178", 0.3)
for pp in range(5): c("tick", f"w:178+{pp * 0.09:.2f}", 0.25); c("coin-soft", f"w:178+{pp * 0.09 + 0.05:.2f}", 0.16)
c("pop", "w:179+0.05", 0.4); c("chime", "w:180", 0.3)
# s18 the wrong question: the wheel again, hours climbing, the pay frozen
for k in range(1, 9): c("tick", f"w:181+{0.2 + k * 0.3:.2f}", 0.16)
c("pop", "w:181+0.05", 0.3); c("pop", "w:184-0.05", 0.45)
c("whoosh-short", "w:186+0.05", 0.25); c("stamp", "w:186+0.2", 0.35); c("thud", "w:186+0.2", 0.3)
# s19 the right question: coins join the orbit one per word
c("pop", "w:192-0.08", 0.45)
for w, o in ((192, 0.05), (193, 0), (194, 0), (196, 0), (197, 0), (198, 0)): c("pop", f"w:{w}+{o}", 0.22); c("coin-soft", f"w:{w}+{o + 0.05:.2f}", 0.28)
c("ping", "w:198+0.1", 0.25)
# s20 the final image
c("pop", "w:199-0.05", 0.4); c("rise", "w:201", 0.35); c("ping", "w:203+0.2", 0.3)
c("swell", "w:204-1.2", 0.4); c("whoosh-short", "w:204-0.05", 0.3); c("thud", "w:204+0.3", 0.45)
for q in range(9): c("pop", f"w:204+{0.3 + q * 0.11:.2f}", 0.14)
c("sparkle", "w:205", 0.35); c("pop", "w:205", 0.35); c("sparkle", "w:206+0.1", 0.4); c("chime", "w:206+0.3", 0.45)

C = [[n, w.replace("+-", "-"), v] for n, w, v in C]
here = os.path.dirname(os.path.abspath(__file__))
json.dump({"note": "[sound, when, volume]. when = w:<word index>[+/-s] or t:<seconds>. Made by src/make_sfx.py.", "cues": C},
          open(os.path.join(here, "sfx.json"), "w", encoding="utf-8"), indent=1)
print(len(C), "cues")
