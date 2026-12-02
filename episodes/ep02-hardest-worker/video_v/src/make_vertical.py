"""One-time conversion of the 16:9 scenes (copied from ../video/src/scenes) into a 9:16 layout.
Side-by-side parts are stacked top/bottom with group translates, readouts move under their subject, pills shrink where
they would be wider than the tall frame, and every camera is re-aimed for 1080x1920. Run once on a fresh copy.
usage: python -I src/make_vertical.py   (from the video_v folder)"""
import os

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes")


def R(s, a, b):
    assert a in s, f"missing: {a[:90]}"
    return s.replace(a, b, 1)


def wrap(s, first, last, t, extra=""):
    """Wrap the lines from the one containing `first` to the next one containing `last` in <g transform=t>."""
    L = s.split("\n")
    i = next(k for k, l in enumerate(L) if first in l)
    j = next(k for k in range(i, len(L)) if last in L[k])
    L.insert(j + 1, "  </g>")
    L.insert(i, f'  <g transform="{t}">' + extra)
    return "\n".join(L)


def wrapl(s, marker, t):
    """Wrap the single line containing `marker`."""
    L = s.split("\n")
    i = next(k for k, l in enumerate(L) if marker in l)
    L[i] = f'  <g transform="{t}">' + L[i].strip() + "</g>"
    return "\n".join(L)


def edit(sid, fn):
    p = os.path.join(D, sid + ".html")
    s = open(p, encoding="utf-8").read()
    s = fn(s)
    open(p, "w", encoding="utf-8").write(s)
    print("vertical:", sid)


def s1(s):
    s = R(s, "<!--@floor x1=120 x2=1800 y=800-->", "<!--@floor x1=380 x2=860 y=800-->")
    s = R(s, "  <!--@spot x=1330 y=800-->\n", "")
    s = R(s, "  <!--@pawn id=s1-hero x=1330", "  <!--@spot x=1330 y=800-->\n  <!--@floor x1=1130 x2=1650 y=800-->\n  <!--@pawn id=s1-hero x=1330")
    s = wrap(s, "<!--@spot x=1330", "s1-hhours", "translate(-710 -560)")
    s = R(s, "<!--@pill id=s1-pill x=640 y=290", "<!--@pill id=s1-pill x=620 y=-330")
    s = R(s, "K.camSet(tl, CAM, 0, 985, 585, 1.36);", "K.camSet(tl, CAM, 0, 620, 332, 1.04);")
    s = R(s, "K.camMove(tl, CAM, 0, DUR, 990, 590, 1.42, \"none\");", "K.camMove(tl, CAM, 0, DUR, 620, 329, 1.08, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 990, 590, 1.42);", "K.exit(tl, CAM, BLUR, DUR, 620, 329, 1.08);")


def s2(s):
    s = R(s, "<!--@floor x1=160 x2=1760 y=800 dash=1-->", "<!--@floor x1=900 x2=1420 y=1100 dash=1-->")
    s = wrap(s, "<!--@label id=s2-most x=380", "</g>", "translate(780 300)")
    s = R(s, "K.enter(tl, CAM, BLUR, 860, 500, 1.3);", "K.enter(tl, CAM, BLUR, 1040, 666, 1.22);")
    s = R(s, "880, 500, 1.36, \"none\");", "1040, 660, 1.26, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 880, 500, 1.36, \"down\");", "K.exit(tl, CAM, BLUR, DUR, 1040, 660, 1.26, \"down\");")


def s3(s):
    s = R(s, "<!--@floor x1=120 x2=1800 y=800-->", "<!--@floor x1=330 x2=1250 y=800-->")
    s = R(s, "<!--@pill id=s3-pill x=560 y=380", "<!--@pill id=s3-pill x=780 y=70")
    s = R(s, '<g id="s3-pullg">', '<g transform="translate(-300 0)"><g id="s3-pullg">')
    s = R(s, '  </g>\n  <g id="s3-crowd">', '  </g></g>\n  <g id="s3-crowd">')
    s = R(s, "<!--@label id=s3-catch x=1390 y=560", "<!--@label id=s3-catch x=1300 y=560")
    s = R(s, "translate(1010 405)", "translate(530 235)")
    s = R(s, "K.enter(tl, CAM, BLUR, 880, 560, 1.32, \"down\");", "K.enter(tl, CAM, BLUR, 782, 506, 1.15, \"down\");")
    s = R(s, "860, 565, 1.4, \"none\");", "782, 500, 1.2, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 860, 565, 1.4);", "K.exit(tl, CAM, BLUR, DUR, 782, 500, 1.2);")


def s4(s):
    s = R(s, "<!--@floor x1=120 x2=1800 y=806-->", "<!--@floor x1=330 x2=1420 y=806-->")
    s = R(s, "<!--@pill id=s4-pill x=930 y=235", "<!--@pill id=s4-pill x=870 y=150")
    s = R(s, "<!--@label id=s4-paidl x=1470 y=570", "<!--@label id=s4-paidl x=1250 y=880")
    s = R(s, '<!--@money id=s4-paid x=1470 y=660 text="$0" size=84-->', '<!--@money id=s4-paid x=1250 y=990 text="$0" size=110-->')
    s = R(s, "K.enter(tl, CAM, BLUR, 920, 560, 1.3);", "K.enter(tl, CAM, BLUR, 860, 616, 1.0);")
    s = R(s, "935, 560, 1.36, \"none\");", "860, 610, 1.04, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 935, 560, 1.36, \"zoom\", 1250, 650);", "K.exit(tl, CAM, BLUR, DUR, 860, 610, 1.04, \"zoom\", 1250, 650);")


def s5(s):
    s = R(s, "<!--@floor x1=200 x2=1760 y=780 dash=1-->", "<!--@floor x1=900 x2=1600 y=780 dash=1-->")
    s = wrap(s, "<!--@card id=s5-deal", "<!--@/card-->", "translate(550 -420)")
    s = R(s, 'd="M990 400 Q940 400 905 450"', 'd="M1250 352 L1250 302"')
    s = R(s, "<!--@ring id=s5-r1 x=700 y=540 r=120-->", "<!--@ring id=s5-r1 x=1250 y=120 r=120-->")
    s = R(s, "<!--@pill id=s5-pill x=980 y=200", "<!--@pill id=s5-pill x=1250 y=-150")
    s = R(s, "K.enter(tl, CAM, BLUR, 990, 520, 1.3, \"zoom\");", "K.enter(tl, CAM, BLUR, 1250, 379, 1.26, \"zoom\");")
    s = R(s, "1000, 520, 1.36, \"none\");", "1250, 375, 1.3, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 1000, 520, 1.36, \"down\");", "K.exit(tl, CAM, BLUR, DUR, 1250, 375, 1.3, \"down\");")


def s6(s):
    s = wrap(s, "<!--@card id=s6-board", "<!--@/card-->", "translate(-620 470)")
    s = R(s, '<g transform="rotate(-9 1340 560)">', '<g transform="translate(-620 470)"><g transform="rotate(-9 1340 560)">')
    s = R(s, "SOLD OUT</text>\n  </g></g></g>", "SOLD OUT</text>\n  </g></g></g></g>")
    s = R(s, "<!--@ring id=s6-r1 x=1340 y=560 r=140-->", "<!--@ring id=s6-r1 x=720 y=1030 r=140-->")
    s = R(s, "<!--@pill id=s6-pill x=1010 y=170", "<!--@pill id=s6-pill x=720 y=150")
    s = R(s, "{ x: 390, y: dy, rotation", "{ x: -230 + ((j % 3) - 1) * 50, y: 520 + dy * 0.5, rotation")
    s = R(s, "K.enter(tl, CAM, BLUR, 1010, 500, 1.3, \"down\");", "K.enter(tl, CAM, BLUR, 720, 688, 1.26, \"down\");")
    s = R(s, "1020, 500, 1.35, \"none\");", "720, 684, 1.3, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 1020, 500, 1.35);", "K.exit(tl, CAM, BLUR, DUR, 720, 684, 1.3);")


def s7(s):
    T = "translate(-560 620)"
    s = R(s, "<!--@floor x1=200 x2=1720 y=800-->", f'<!--@floor x1=280 x2=1000 y=800-->\n  <g transform="{T}"><!--@floor x1=1000 x2=1720 y=800--></g>')
    for m in ("<!--@spot x=1240", "<!--@pawn id=s7-b ", "<!--@label id=s7-bl", '<rect x="1360" y="704"', '<rect x="1390" y="690"', '<circle cx="1420" cy="680"'):
        s = wrapl(s, m, T)
    s = wrap(s, "<!--@card id=s7-cb", "<!--@/card-->", T)
    s = wrap(s, 'translate(1540 690)"><g id="s7-knife">', "</g></g>", T)
    s = R(s, "translate(960 430)", "translate(690 919)")
    s = R(s, "<!--@ring id=s7-r0 x=960 y=430 r=60-->", "<!--@ring id=s7-r0 x=690 y=919 r=60-->")
    s = R(s, "<!--@pill id=s7-pill x=960 y=200", "<!--@pill id=s7-pill x=690 y=210")
    s = R(s, "K.enter(tl, CAM, BLUR, 960, 530, 1.32);", "K.enter(tl, CAM, BLUR, 680, 912, 1.02);")
    s = R(s, "960, 535, 1.38, \"none\");", "680, 910, 1.05, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 960, 535, 1.38, \"zoom\", 680, 640);", "K.exit(tl, CAM, BLUR, DUR, 680, 910, 1.05, \"zoom\", 680, 640);")


def s8(s):
    T = "translate(-560 420)"
    s = R(s, "<!--@floor x1=200 x2=1760 y=820-->", "<!--@floor x1=330 x2=880 y=820-->")
    s = R(s, "<!--@pill id=s8-pill x=1060 y=195", "<!--@pill id=s8-pill x=760 y=150")
    s = R(s, '  <g id="s8-plates"></g>\n', "")
    s = R(s, "  <!-- heat lamps over the pass -->", '  <g id="s8-plates"></g>\n  <!-- heat lamps over the pass -->')
    s = R(s, '<line x1="1150" y1="140" x2="1150" y2="420"/><line x1="1310" y1="140" x2="1310" y2="420"/>',
          '<line x1="1150" y1="380" x2="1150" y2="420"/><line x1="1310" y1="380" x2="1310" y2="420"/>')
    s = wrap(s, "<!-- heat lamps over the pass -->", "<!--@ring id=s8-r0", T, "<!--@floor x1=840 x2=1700 y=820-->")
    s = R(s, "{ x: 110 + j * 74, y: 0, duration: 0.34", "{ x: 110 + j * 74 - 560, y: 420, duration: 0.45")
    s = R(s, "K.enter(tl, CAM, BLUR, 990, 560, 1.3, \"zoom\");", "K.enter(tl, CAM, BLUR, 705, 731, 1.14, \"zoom\");")
    s = R(s, "1005, 560, 1.36, \"none\");", "705, 725, 1.18, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 1005, 560, 1.36);", "K.exit(tl, CAM, BLUR, DUR, 705, 725, 1.18);")


def s9(s):
    s = R(s, "<!--@floor x1=200 x2=1720 y=800-->", "<!--@floor x1=380 x2=1400 y=800-->")
    s = R(s, '<g id="s9-rig">', '<g transform="translate(-90 0)"><g id="s9-rig">')
    s = R(s, '  </g>\n  <g id="s9-rec">', '  </g></g>\n  <g transform="translate(-90 0)"><g id="s9-rec">')
    s = R(s, "REC</text></g>", "REC</text></g></g>")
    s = R(s, "<!--@ring id=s9-r0 x=1170 y=560 r=50-->", "<!--@ring id=s9-r0 x=1080 y=560 r=50-->")
    s = R(s, '<!--@label id=s9-filmed x=1300 y=860 text="FILMED: 0" color=#d8d8d8-->', '<!--@label id=s9-filmed x=885 y=900 text="FILMED: 0" size=34 color=#d8d8d8-->')
    s = R(s, "<!--@pill id=s9-pill x=960 y=255", "<!--@pill id=s9-pill x=885 y=150")
    s = R(s, "K.enter(tl, CAM, BLUR, 960, 560, 1.32);", "K.enter(tl, CAM, BLUR, 885, 550, 1.07);")
    s = R(s, "965, 560, 1.37, \"none\");", "885, 545, 1.1, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 965, 560, 1.37, \"down\");", "K.exit(tl, CAM, BLUR, DUR, 885, 545, 1.1, \"down\");")


def s10(s):
    s = R(s, "<!--@floor x1=200 x2=1720 y=800-->", "<!--@floor x1=500 x2=1450 y=1360-->")
    s = R(s, '<g transform="translate(530 800) scale(1.45) translate(-530 -800)">', '<g transform="translate(830 1360) scale(1.45) translate(-530 -800)">')
    s = R(s, '<g transform="translate(60 -70)"><g id="s10-z"', '<g transform="translate(230 500)"><g id="s10-z"')
    s = R(s, "<!--@icon id=s10-moon name=moon x=300 y=330 size=96-->", "<!--@icon id=s10-moon name=moon x=1250 y=1130 size=96-->")
    s = R(s, '<g id="s10-stars"', '<g transform="translate(700 700)"><g id="s10-stars"')
    s = R(s, '<circle cx="240" cy="470" r="2.5"/>\n  </g>', '<circle cx="240" cy="470" r="2.5"/>\n  </g></g>')
    s = R(s, '<!--@label id=s10-vl x=1420 y=410 text="VIEWS" size=24', '<!--@label id=s10-vl x=960 y=815 text="VIEWS" size=24')
    s = R(s, '<!--@money id=s10-views x=1420 y=520 text="0" size=110-->', '<!--@money id=s10-views x=960 y=930 text="0" size=120-->')
    s = R(s, "<!--@ring id=s10-r0 x=1420 y=480 r=90-->", "<!--@ring id=s10-r0 x=960 y=890 r=90-->")
    s = R(s, "<!--@pill id=s10-pill x=540 y=190", "<!--@pill id=s10-pill x=960 y=150")
    s = R(s, "K.enter(tl, CAM, BLUR, 960, 520, 1.25, \"down\");", "K.enter(tl, CAM, BLUR, 970, 812, 1.05, \"down\");")
    s = R(s, "955, 520, 1.3, \"none\");", "970, 808, 1.08, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 955, 520, 1.3, \"zoom\", 960, 480);", "K.exit(tl, CAM, BLUR, DUR, 970, 808, 1.08, \"zoom\", 960, 480);")


def split_common(s, sid):   # s11 and s12 share one frame (carry-over cut): right half moves 300 px left
    s = R(s, "<!--@floor x1=120 x2=1800 y=820-->", "<!--@floor x1=330 x2=1000 y=820-->")
    s = R(s, 'x1="820" y1="270" x2="820" y2="900"', 'x1="677" y1="270" x2="677" y2="900"')
    s = R(s, "<!--@spot x=1060 y=820", "<!--@spot x=760 y=820")
    s = R(s, f"<!--@pawn id={sid}-chef x=1060", f"<!--@pawn id={sid}-chef x=760")
    s = R(s, f"<!--@card id={sid}-right x=1110", f"<!--@card id={sid}-right x=810")
    s = R(s, f"<!--@label id={sid}-r1 x=1110", f"<!--@label id={sid}-r1 x=810")
    return s


def s11(s):
    s = split_common(s, "s11")
    s = R(s, "<!--@label id=s11-skb x=1095", "<!--@label id=s11-skb x=795")
    s = R(s, '<path d="M1170 864', '<path d="M870 864')
    s = R(s, "<!--@ring id=s11-q1 x=1110", "<!--@ring id=s11-q1 x=810")
    s = R(s, "<!--@pill id=s11-pill x=820 y=200", "<!--@pill id=s11-pill x=660 y=200")
    s = R(s, "K.enter(tl, CAM, BLUR, 1000, 525, 1.22, \"zoom\");", "K.enter(tl, CAM, BLUR, 650, 569, 1.5, \"zoom\");")
    return R(s, "1000, 525, 1.27, \"power1.out\");", "650, 569, 1.55, \"power1.out\");")


def s12(s):
    s = split_common(s, "s12")
    s = R(s, "<!--@ring id=s12-r0 x=1110", "<!--@ring id=s12-r0 x=810")
    s = R(s, '<!--@money id=s12-x x=1470 y=770 text="×1" size=96-->', '<!--@money id=s12-x x=660 y=1440 text="×1" size=110-->')
    s = R(s, "<!--@label id=s12-paidR x=1470 y=876", "<!--@label id=s12-paidR x=660 y=1525")
    s = R(s, "x = 1300 + c * 115, y = 330 + r * 125", "x = 488 + c * 115, y = 1010 + r * 125")
    s = R(s, "{ x: 1110 - p[0], y: 430 - p[1]", "{ x: 810 - p[0], y: 430 - p[1]")
    s = R(s, "K.enter(tl, CAM, BLUR, 1000, 525, 1.27, \"none\");", "K.enter(tl, CAM, BLUR, 650, 569, 1.55, \"none\");")
    s = R(s, 'K.camMove(tl, CAM, 0.05, DUR - 0.05, 1005, 525, 1.31, "none");',
          'K.camMove(tl, CAM, 0.05, T(124, -0.1) - 0.05, 650, 925, 0.97, "power2.inOut");\n'
          '  K.camMove(tl, CAM, T(124, -0.1), DUR - T(124, -0.1), 650, 930, 1.0, "none");')
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 1005, 525, 1.31);", "K.exit(tl, CAM, BLUR, DUR, 650, 930, 1.0);")


def s13(s):
    s = R(s, "<!--@floor x1=200 x2=1740 y=800-->", "<!--@floor x1=380 x2=800 y=800-->")
    s = wrap(s, "<!-- copy machine -->", '<g id="s13-smoke"', "translate(-700 760)", "<!--@floor x1=1100 x2=1760 y=800-->")
    s = R(s, "translate(905 540)", "translate(600 790)")
    s = R(s, "<!--@ring id=s13-r0 x=905 y=540", "<!--@ring id=s13-r0 x=600 y=790")
    s = R(s, "<!--@pill id=s13-time x=520 y=250", "<!--@pill id=s13-time x=560 y=250")
    s = R(s, "<!--@pill id=s13-made x=1270 y=250", "<!--@pill id=s13-made x=730 y=890")
    s = R(s, "K.enter(tl, CAM, BLUR, 975, 530, 1.25);", "K.enter(tl, CAM, BLUR, 730, 968, 0.97);")
    s = R(s, "985, 530, 1.29, \"none\");", "730, 965, 1.0, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 985, 530, 1.29, \"down\");", "K.exit(tl, CAM, BLUR, DUR, 730, 965, 1.0, \"down\");")


def s14(s):
    s = R(s, "L1700 1100 L300 1100 Z", "L1700 1800 L300 1800 Z")
    s = R(s, '<g id="s14-flag">', '<g transform="translate(-260 80)"><g id="s14-flag">')
    s = R(s, "MAX</text>\n  </g>", "MAX</text>\n  </g></g>")
    s = R(s, "<!--@card id=s14-en x=1380 y=255", "<!--@card id=s14-en x=1030 y=345")
    s = R(s, '<!--@pill id=s14-pill x=760 y=255 text="EFFORT" text2="HOW MUCH YOU CAN DO"-->', '<!--@pill id=s14-pill x=1030 y=200 text="EFFORT" text2="HOW MUCH YOU CAN DO" size=26-->')
    s = R(s, "K.enter(tl, CAM, BLUR, 990, 570, 1.3, \"down\");", "K.enter(tl, CAM, BLUR, 1030, 622, 1.4, \"down\");")
    s = R(s, "1000, 565, 1.36, \"none\");", "1035, 620, 1.45, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 1000, 565, 1.36);", "K.exit(tl, CAM, BLUR, DUR, 1035, 620, 1.45);")


def s15(s):
    s = R(s, "<!--@floor x1=200 x2=1760 y=860-->", "<!--@floor x1=420 x2=1500 y=860-->")
    s = R(s, '<!--@pill id=s15-pill x=900 y=225 text="LEVERAGE" text2="HOW MANY TIMES YOU GET PAID"-->', '<!--@pill id=s15-pill x=960 y=150 text="LEVERAGE" text2="HOW MANY TIMES YOU GET PAID" size=22-->')
    s = R(s, '<!--@money id=s15-x x=1570 y=470 text="×1" size=110-->', '<!--@money id=s15-x x=960 y=400 text="×1" size=110-->')
    s = R(s, 'tl.set("#s15-hero", { y: -640 }, 0);', 'tl.set("#s15-hero", { y: -1100 }, 0);')
    s = R(s, "K.enter(tl, CAM, BLUR, 975, 560, 1.27);", "K.enter(tl, CAM, BLUR, 960, 545, 1.12);")
    s = R(s, "990, 560, 1.32, \"none\");", "960, 540, 1.15, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 990, 560, 1.32, \"zoom\", 1258, 596);", "K.exit(tl, CAM, BLUR, DUR, 960, 540, 1.15, \"zoom\", 1258, 596);")


def s16(s):
    s = R(s, "<!--@floor x1=200 x2=1720 y=820-->", "<!--@floor x1=200 x2=860 y=820-->")
    s = R(s, '<line x1="960" y1="250" x2="960" y2="900"', '<line x1="250" y1="250" x2="820" y2="250"')
    s = wrap(s, "<!-- right: calm -->", "<!--@ring id=s16-r0", "translate(-880 -620)", "<!--@floor x1=1080 x2=1740 y=820-->")
    s = R(s, "K.enter(tl, CAM, BLUR, 975, 570, 1.3, \"zoom\");", "K.enter(tl, CAM, BLUR, 530, 328, 1.16, \"zoom\");")
    s = R(s, "980, 570, 1.35, \"none\");", "530, 325, 1.2, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 980, 570, 1.35);", "K.exit(tl, CAM, BLUR, DUR, 530, 325, 1.2);")


def s17(s):
    T = "translate(-820 540)"
    s = R(s, "<!--@floor x1=160 x2=1720 y=800-->", "<!--@floor x1=250 x2=710 y=470-->\n  <!--@floor x1=200 x2=760 y=1340-->")
    s = R(s, '<line x1="860" y1="260" x2="860" y2="960"', '<line display="none" x1="860" y1="260" x2="860" y2="960"')
    s = wrapl(s, "<!--@spot x=1300 y=800", T)
    # the worker's own hour block, line and coin are dropped in the tall cut (the board already says paid once)
    a = s.index('  <line id="s17-ll"'); b = s.index('fill="#bdbdbd">1H</text>\n  </g></g>') + len('fill="#bdbdbd">1H</text>\n  </g></g>')
    s = s[:a] + '  <g display="none">\n' + s[a:b] + "\n  </g>" + s[b:]
    s = wrapl(s, "<!--@pawn id=s17-w ", "translate(0 -330)")
    s = R(s, "  <!--@pawn id=s17-hero", f'  <g transform="{T}">\n  <!--@pawn id=s17-hero')
    s = R(s, 'fill="#fff">1H</text>\n  </g></g>', 'fill="#fff">1H</text>\n  </g></g>\n  </g>')
    s = R(s, '<g transform="translate(480 890)"><g id="s17-bL">', '<g transform="translate(480 560)"><g id="s17-bL">')
    s = R(s, '<g transform="translate(1300 890)"><g id="s17-bR">', '<g transform="translate(480 1430)"><g id="s17-bR">')
    s = s.replace('font-size="24" font-weight="800" letter-spacing="3" fill="#9a9a9a">HOURS', 'font-size="30" font-weight="800" letter-spacing="2" fill="#9a9a9a">HOURS')
    s = s.replace('font-size="24" font-weight="800" letter-spacing="2" fill="#9a9a9a">TIMES PAID', 'font-size="28" font-weight="800" letter-spacing="1" fill="#9a9a9a">TIMES PAID')
    s = R(s, '<g transform="translate(860 890)">', '<g transform="translate(480 690)">')
    s = R(s, 'fill="#000">&lt;</text>', 'fill="#000" transform="rotate(90)">&lt;</text>')
    s = R(s, "<!--@pill id=s17-pill x=815 y=215", "<!--@pill id=s17-pill x=480 y=230")
    s = R(s, "<!--@ring id=s17-r0 x=1300 y=520 r=70-->", "<!--@ring id=s17-r0 x=480 y=1060 r=70-->")
    s = R(s, "<!--@ring id=s17-r1 x=1405 y=900 r=80-->", "<!--@ring id=s17-r1 x=585 y=1440 r=80-->")
    s = R(s, "K.enter(tl, CAM, BLUR, 925, 575, 1.22);", "K.enter(tl, CAM, BLUR, 480, 920, 1.04);")
    s = R(s, "935, 575, 1.25, \"none\");", "480, 916, 1.08, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 935, 575, 1.25, \"down\");", "K.exit(tl, CAM, BLUR, DUR, 480, 916, 1.08, \"down\");")


def s18(s):
    s = R(s, "<!--@floor x1=300 x2=1600 y=800-->", "<!--@floor x1=400 x2=1120 y=800-->")
    s = R(s, '<!--@money id=s18-h x=1250 y=560 text="8H" size=120-->', '<!--@money id=s18-h x=760 y=980 text="8H" size=120-->')
    s = R(s, "<!--@label id=s18-paid x=1250 y=660", "<!--@label id=s18-paid x=760 y=1075")
    s = R(s, "<!--@pill id=s18-q x=930 y=265", "<!--@pill id=s18-q x=760 y=250")
    s = R(s, "translate(930 265)", "translate(760 250)")
    s = R(s, "<!--@ring id=s18-r0 x=930 y=265", "<!--@ring id=s18-r0 x=760 y=250")
    s = R(s, "K.enter(tl, CAM, BLUR, 920, 560, 1.36, \"down\");", "K.enter(tl, CAM, BLUR, 760, 683, 1.36, \"down\");")
    s = R(s, "930, 555, 1.45, \"none\");", "760, 680, 1.42, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 930, 555, 1.45);", "K.exit(tl, CAM, BLUR, DUR, 760, 680, 1.42);")


def s19(s):
    s = R(s, "<!--@floor x1=300 x2=1620 y=860-->", "<!--@floor x1=560 x2=1360 y=860-->")
    s = R(s, '<!--@money id=s19-x x=1420 y="520" text="×1" size=110-->', '<!--@money id=s19-x x=960 y=1010 text="×1" size=110-->')
    s = R(s, "<!--@label id=s19-tp x=1420 y=600", "<!--@label id=s19-tp x=960 y=1090")
    s = R(s, 'text="HOW MANY TIMES IT GETS PAID"-->', 'text="HOW MANY TIMES IT GETS PAID" size=22-->')
    s = R(s, "K.enter(tl, CAM, BLUR, 1000, 555, 1.32);", "K.enter(tl, CAM, BLUR, 960, 691, 1.27);")
    s = R(s, "990, 555, 1.37, \"none\");", "960, 688, 1.31, \"none\");")
    return R(s, "K.exit(tl, CAM, BLUR, DUR, 990, 555, 1.37, \"zoom\", 960, 500);", "K.exit(tl, CAM, BLUR, DUR, 960, 688, 1.31, \"zoom\", 960, 500);")


def s20(s):
    s = R(s, 'text="HARD WORK FILLS THE HOUR"-->', 'text="HARD WORK FILLS THE HOUR" size=14-->')
    s = R(s, '<!--@money id=s20-mult x=960 y=215 text="×1" size=150-->', '<!--@money id=s20-mult x=960 y=190 text="×1" size=150-->')
    s = R(s, 'y="330" text-anchor="middle" font-size="58" font-weight="800" letter-spacing="17"', 'y="300" text-anchor="middle" font-size="58" font-weight="800" letter-spacing="12"')
    s = R(s, ">LEVERAGE MULTIPLIES IT</text>", '><tspan x="960">LEVERAGE</tspan><tspan x="960" dy="72">MULTIPLIES IT</tspan></text>')
    s = R(s, '0.65, 960, 560, 1.0, "power3.inOut");', '0.65, 960, 640, 1.3, "power3.inOut");')
    return R(s, '960, 556, 1.04, "none");', '960, 636, 1.34, "none");')


for sid, fn in [("s1", s1), ("s2", s2), ("s3", s3), ("s4", s4), ("s5", s5), ("s6", s6), ("s7", s7), ("s8", s8), ("s9", s9),
                ("s10", s10), ("s11", s11), ("s12", s12), ("s13", s13), ("s14", s14), ("s15", s15), ("s16", s16), ("s17", s17),
                ("s18", s18), ("s19", s19), ("s20", s20)]:
    edit(sid, fn)
