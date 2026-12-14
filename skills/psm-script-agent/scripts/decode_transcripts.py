"""Transcript decoder used to build FS-9 (references/evidence/SCRIPT_DECODE.md).
Set FS_RESEARCH_DIR, FS_FULL_SCRIPTS_DIR, FS_VIRAL_TRANSCRIPT to point at your own transcript folders.

Loaders: turn every transcript source into a list of timed words [(t_sec, word)].
Sources: research/subs VTTs (word-timed YouTube auto captions), research/kkcreate VTTs,
Script-Agent full_scripts JSON snippets, user_viral_video transcript.json.
"""
import json, os, re, glob

RES = os.environ.get("FS_RESEARCH_DIR", os.path.join(os.getcwd(), "research"))  # folder with subs/, kkcreate/, lists/
FULL = os.environ.get("FS_FULL_SCRIPTS_DIR", os.path.join(os.getcwd(), "full_scripts"))
VIRAL = os.environ.get("FS_VIRAL_TRANSCRIPT", os.path.join(os.getcwd(), "viral_transcript.json"))
SCR = os.path.dirname(os.path.abspath(__file__))

TS = re.compile(r"(\d+):(\d\d):(\d\d)\.(\d+)")
CUE = re.compile(r"^(\d+:\d\d:\d\d\.\d+)\s+-->\s+(\d+:\d\d:\d\d\.\d+)")
INLINE = re.compile(r"<(\d+:\d\d:\d\d\.\d+)>")
NOISE = {"&gt;&gt;", "[music]", "[संगीत]", "[இசை]", "[applause]", "[laughter]", "[हंसी]", "[प्रशंसा]"}


def tsec(s):
    m = TS.match(s)
    h, mi, se, frac = m.groups()
    return int(h) * 3600 + int(mi) * 60 + int(se) + float("0." + frac)


def clean_word(w):
    w = w.replace("&gt;", ">").replace("&amp;", "&").replace("&#39;", "'").replace("&quot;", '"')
    return w.strip()


def parse_vtt(path):
    raw = open(path, encoding="utf-8", errors="replace").read().replace("\r", "")
    rolling = "align:start position:0%" in raw
    blocks = raw.split("\n\n")
    words = []
    last_line = None
    for b in blocks:
        lines = b.split("\n")
        ci = next((i for i, l in enumerate(lines) if CUE.match(l)), None)
        if ci is None:
            continue
        st, en = CUE.match(lines[ci]).groups()
        st, en = tsec(st), tsec(en)
        text_lines = [l for l in lines[ci + 1:]]
        if rolling:
            if en - st < 0.05:  # 10 ms snapshot cue, repeats text
                continue
            # new text is the last non-blank line
            nb = [l for l in text_lines if l.strip()]
            if not nb:
                continue
            line = nb[-1]
            plain = INLINE.sub("", line).replace("<c>", "").replace("</c>", "")
            if "<" not in line and plain == last_line:
                continue
            last_line = plain
            # split on inline timestamps
            parts = re.split(r"(<\d+:\d\d:\d\d\.\d+>)", line)
            cur_t = st
            for p in parts:
                m = INLINE.fullmatch(p)
                if m:
                    cur_t = tsec(m.group(1))
                    continue
                p = p.replace("<c>", "").replace("</c>", "")
                for w in p.split():
                    w = clean_word(w)
                    if w == ">>":
                        words.append((cur_t, "§CLIP"))
                    elif w and w not in NOISE:
                        words.append((cur_t, w))
        else:
            txt = " ".join(l for l in text_lines if l.strip())
            txt = re.sub(r"<[^>]+>", "", txt)
            ws = [clean_word(w) for w in txt.split()]
            ws = [w for w in ws if w and w not in NOISE]
            if not ws:
                continue
            step = (en - st) / max(len(ws), 1)
            for i, w in enumerate(ws):
                words.append((st + i * step, w))
    return words


def parse_snippets(snips):
    words = []
    for i, s in enumerate(snips):
        st = float(s["start"])
        dur = float(s.get("duration", 2.0))
        if i + 1 < len(snips):
            dur = max(0.2, min(dur, float(snips[i + 1]["start"]) - st)) if float(snips[i + 1]["start"]) > st else dur
        ws = [clean_word(w) for w in s["text"].split()]
        ws = ["§CLIP" if w == ">>" else w for w in ws]
        ws = [w for w in ws if w and w not in NOISE]
        for k, w in enumerate(ws):
            words.append((st + k * dur / max(len(ws), 1), w))
    return words


def script_lang(words):
    txt = "".join(w for _, w in words)
    ta = sum(1 for c in txt if "\u0B80" <= c <= "\u0BFF")
    hi = sum(1 for c in txt if "\u0900" <= c <= "\u097F")
    la = sum(1 for c in txt if c.isascii() and c.isalpha())
    tot = max(ta + hi + la, 1)
    shares = {"ta": ta / tot, "hi": hi / tot, "en": la / tot}
    return max(shares, key=shares.get), shares


def read_list(path):
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8", errors="replace"):
        p = line.strip().split("|")
        if len(p) >= 4:
            try:
                v = int(p[1])
            except ValueError:
                v = None
            out[p[0]] = (v, p[3] if len(p) > 3 else "")
    return out


def views_db():
    db = {}
    for f in ["THINKSCHOOL.txt", "ProfessorOfHow.txt", "firstselfietamil.txt", "professorofai.official.txt", "kkcreate.txt"]:
        db.update(read_list(os.path.join(RES, "lists", f)))
    fsv = os.path.join(RES, "lists", "fullscript_views.txt")
    if os.path.exists(fsv):
        for line in open(fsv, encoding="utf-8", errors="replace"):
            p = line.strip().split("|")
            if len(p) >= 5:
                try:
                    db[p[0]] = (int(p[1]), p[4])
                except ValueError:
                    pass
    return db


CHANNEL_NAMES = {"fs": "FirstSelfie", "ts": "Think School", "ph": "Professor of How", "pa": "Professor of AI",
                 "kk": "KK Create", "thinkschool": "Think School", "aevytv": "Aevy TV", "dhruvrathee": "Dhruv Rathee",
                 "keerthika": "Keerthi (keerthika)", "willpowerstar": "WillPowerStar"}
# non-documentary formats excluded from channel medians
NON_DOC = {"hjxaqZmvVPA": "50-min masterclass", "mfvOJYW25JQ": "long interview", "foEYL-ElhTc": "long interview",
           "YM0XJH2zA0A": "English ASR on Tamil speech - unusable", "043qBi8qw-Q": "celebrity interview", "Cj4TXpb6zzk": "company vlog/interview"}
# preference order of subtitle languages per prefix
PREF = {"fs": ["ta-orig", "ko-orig", "en-orig"], "ts": ["en-orig", "en"], "ph": ["hi-orig", "hi"], "pa": ["en-orig", "en"]}


def load_all():
    vids = []
    vdb = views_db()
    # research subs
    subs = os.path.join(RES, "subs")
    for line in open(os.path.join(RES, "ids.txt"), encoding="utf-8"):
        p = line.split()
        if len(p) != 2:
            continue
        pre, vid = p
        path = None
        for lang in PREF[pre]:
            c = os.path.join(subs, f"{pre}_{vid}.{lang}.vtt")
            if os.path.exists(c):
                path = c
                break
        if not path:
            continue
        vids.append(dict(key=f"{pre}_{vid}", channel=CHANNEL_NAMES[pre], cid=pre, vid=vid, src=path,
                         words=parse_vtt(path), translation=False))
    # KK Create
    for path in sorted(glob.glob(os.path.join(RES, "kkcreate", "kk_*.hi-orig.vtt"))):
        vid = os.path.basename(path)[3:].split(".hi-orig")[0]
        vids.append(dict(key=f"kk_{vid}", channel="KK Create", cid="kk", vid=vid, src=path, words=parse_vtt(path), translation=False))
    for path in sorted(glob.glob(os.path.join(RES, "kkcreate", "kk_*.en-*.vtt"))):
        vid = os.path.basename(path)[3:].split(".en-")[0]
        vids.append(dict(key=f"kkEN_{vid}", channel="KK Create (EN subs)", cid="kk", vid=vid, src=path, words=parse_vtt(path), translation=True))
    # full scripts
    for path in sorted(glob.glob(os.path.join(FULL, "*_full_script.json"))):
        d = json.load(open(path, encoding="utf-8"))
        ch = d["channel"]
        vids.append(dict(key=f"{ch}_{d['video_id']}", channel=CHANNEL_NAMES.get(ch, ch), cid=ch, vid=d["video_id"], src=path,
                         words=parse_snippets(d["snippets"]), translation=False, title_src=d.get("title", ""), dur_src=d.get("duration_sec")))
    # viral hit English translation
    d = json.load(open(VIRAL, encoding="utf-8"))
    vids.append(dict(key="fsEN_lA_ctAX_REg", channel="FirstSelfie (EN translation)", cid="fs", vid="lA_ctAX_REg", src=VIRAL,
                     words=parse_snippets(d), translation=True))
    for v in vids:
        v["lang"], v["shares"] = script_lang(v["words"])
        vw = vdb.get(v["vid"])
        v["views"] = vw[0] if vw else None
        v["title"] = (vw[1] if vw else "") or v.get("title_src", "")
        v["duration"] = max((t for t, _ in v["words"]), default=0)
        if v.get("dur_src"):
            v["duration"] = max(v["duration"], float(v["dur_src"]))
        v["format_note"] = NON_DOC.get(v["vid"], "")
    return vids


# =====================================================================
# ANALYSIS
# =====================================================================
import csv, statistics, sys
from collections import defaultdict

PUNCT = ".,?!।\"'“”‘’:;()[]…-–—"


def norm(tok):
    return tok.strip(PUNCT).lower()


# marker lists: plain = exact token match (after stripping punctuation); trailing * = prefix match;
# entries containing a space = phrase (substring of space-joined normalised text)
M = {
 "en": dict(
  interrog=None,
  bridge=["but why", "why?", "how?", "so what", "the question is", "here's the thing", "here's the catch", "here's the twist",
          "here's the problem", "what does this mean", "guess what", "you know what", "think about it", "think about this",
          "why is that", "but how", "but what", "and why", "so why", "the answer is", "the reason is"],
  loop=["in this video", "by the end", "till the end", "stay till", "stay with me", "but that's not", "that is not all", "that's not all",
        "twist", "we'll come back", "more on that later", "later in this video", "there's a catch", "here's the catch",
        "what happened next", "but wait", "the real reason", "the real story", "the real question", "but before that", "but first",
        "keep watching", "will become clear", "you will find out", "you will also find out", "you'll find out", "you will be surprised",
        "you'll be surprised", "i'll tell you", "i will tell you", "i'll explain", "i'll show you", "we will see", "we'll see",
        "let's find out", "in this documentary", "but more on", "we promised"],
  twist=["twist", "but then", "everything changed", "suddenly", "that's when", "this is where", "turns out", "turned out", "little did",
         "out of nowhere", "nobody expected", "no one expected", "but there was a problem", "the problem was", "shocking", "shocked"],
  pivot=["but", "however", "yet"],
  story=["he", "she", "his", "her", "him", "told", "said", "asked", "died", "killed", "born", "married", "wife", "husband", "son",
         "daughter", "father", "mother", "family", "brother", "sister", "friend", "boy", "girl", "man", "woman", "years old", "night"],
  abstract=["market", "markets", "economy", "economic", "company", "companies", "revenue", "profit", "profits", "billion", "million",
            "trillion", "percent", "gdp", "government", "policy", "system", "industry", "business", "investors", "stock", "price",
            "prices", "cost", "costs", "data", "rate", "growth", "sector", "tax", "valuation", "debt"],
  first=["i", "i'm", "i've", "i'll", "me", "my", "we", "we're", "we've", "us", "our"],
  second=["you", "your", "you're", "you've", "you'll"],
  magn=["million", "billion", "trillion", "crore", "crores", "lakh", "lakhs", "thousand", "hundred", "percent"],
  sponsor=["sponsor", "sponsored", "brought to you", "in partnership", "partnered with", "use code", "link in the description",
           "link in description", "discount", "my friends at", "fill the form"],
  cta=["subscribe", "like button", "hit the like", "comment", "comments", "share this", "bell icon"],
  nextv=["next video", "next one", "watch this video", "this video", "click here", "suggested video", "watch it"],
  lessons=["lesson", "lessons", "learn", "takeaway", "what we can", "what can we", "we all need to", "the moral", "for you", "for us"],
  origin=["start from the beginning", "let's go back", "let me take you back", "to understand this", "to understand the",
          "to understand why", "to understand how", "you first need to", "first need to understand", "it all started", "it all began",
          "the story begins", "this whole thing started", "let's start with"],
 ),
 "hi": dict(
  interrog=["क्यों", "कैसे", "क्या", "कौन", "कहां", "कहाँ", "कितना", "कितने", "कितनी", "किसने", "किसको", "किसके", "किसकी"],
  bridge=["लेकिन क्यों", "पर क्यों", "आखिर क्यों", "ऐसा क्यों", "क्यों?", "कैसे?", "सवाल यह", "सवाल ये", "सवाल सिर्फ", "देखो हुआ",
          "हुआ कुछ यूं", "हुआ कुछ ये", "तो हुआ क्या", "अब सवाल", "आखिर ऐसा", "जवाब है", "वजह है"],
  loop=["इस वीडियो में", "वीडियो के एंड", "आखिर तक", "एंड तक", "ट्विस्ट", "असली कहानी", "असली वजह", "असली खेल", "कहानी यहीं",
        "यहीं खत्म नहीं", "आगे जाकर", "आगे बताऊंगा", "आगे बताएंगे", "आगे बताऊँगा", "बताऊंगा", "आगे देखेंगे", "जानेंगे",
        "रुकिए", "उससे पहले", "जब आप वो सुनोगे", "सोच में पड़ जाओगे", "हैरान", "चौंक", "पर कहानी", "लेकिन कहानी", "सवाल यह",
        "सवाल ये", "सवाल सिर्फ", "आगे चलकर"],
  twist=["ट्विस्ट", "लेकिन फिर", "लेकिन तभी", "तभी", "अचानक", "असली खेल", "यहीं से", "पता चला", "सब कुछ बदल", "हैरान", "चौंक",
         "किसी को नहीं पता"],
  pivot=["लेकिन", "मगर", "बल्कि", "हालांकि", "बट"],
  story=["उसने", "उसकी", "उसके", "उसे", "उसको", "उन्होंने", "उनकी", "उनके", "उन्हें", "बोला", "बोली", "कहा", "बेटा", "बेटी", "पत्नी",
         "पति", "मां", "पिता", "पापा", "भाई", "बहन", "परिवार", "लड़का", "लड़की", "आदमी", "औरत", "मौत", "रात", "साल का", "साल की",
         "बच्चा", "बच्चे", "बच्ची"],
  abstract=["मार्केट*", "इकोनॉमी*", "कंपनी*", "कंपनियों", "रेवेन्यू", "प्रॉफिट", "बिलियन", "मिलियन", "करोड़*", "परसेंट", "प्रतिशत",
            "सरकार*", "गवर्नमेंट", "पॉलिसी", "सिस्टम", "इंडस्ट्री", "बिजनेस", "बिज़नेस", "कीमत", "प्राइस", "डाटा", "डेटा", "टैक्स",
            "ग्रोथ", "सेक्टर", "इन्वेस्ट*"],
  first=["मैं", "मैंने", "मुझे", "मेरा", "मेरी", "मेरे", "हम", "हमने", "हमें", "हमारा", "हमारी", "हमारे", "आई", "वी"],
  second=["आप", "आपको", "आपके", "आपकी", "आपने", "तुम", "तुम्हें", "तुम्हारा", "यू", "योर"],
  magn=["करोड़*", "लाख", "हजार", "हज़ार", "मिलियन", "बिलियन", "ट्रिलियन", "परसेंट", "प्रतिशत"],
  sponsor=["स्पॉन्सर", "स्पॉन्सर्ड", "डिस्क्रिप्शन", "पार्टनर", "कूपन", "डिस्काउंट", "फ्री टीथ", "इंश्योरेंस लेना"],
  cta=["सब्सक्राइब", "लाइक", "कमेंट", "कमेंट्स", "शेयर", "बेल"],
  nextv=["इस वीडियो", "अगली वीडियो", "अगले वीडियो", "नेक्स्ट वीडियो", "क्लिक", "देखो", "ये वीडियो", "यह वीडियो"],
  lessons=["सीख", "सबक", "लेसन", "हमें", "मैसेज"],
  origin=["शुरू से शुरू", "शुरुआत से", "कहानी शुरू होती", "बात है साल", "समझने के लिए", "बात करते हैं साल"],
 ),
 "ta": dict(
  interrog=["என்ன", "என்னன்னா", "என்னன்னு", "என்னது", "என்னென்ன", "ஏன்", "எப்படி", "எப்படின்னா", "யார்", "யாரு", "எங்க", "எங்கே",
            "எவ்வளவு", "எவ்வளவுன்னா", "எதுக்கு", "எதுக்காக", "எத்தனை"],
  bridge=["ஏன்?", "ஆனா ஏன்", "கேள்வி", "என்னன்னா", "எப்படின்னா", "எவ்வளவுன்னா", "ஏன்னு கேட்டா", "காரணம் என்ன", "என்ன காரணம்",
          "என்ன நடந்துச்சு", "என்ன நடந்திருக்கு"],
  loop=["இந்த வீடியோல", "இந்த வீடியோவுல", "இந்த வீடியோவில", "கடைசி வரை", "ட்விஸ்ட்", "உண்மையான காரணம்", "அதுக்கு முன்னாடி",
        "இதுக்கு முன்னாடி", "பின்னாடி சொல்றேன்", "சொல்றேன்", "பார்க்கலாம்", "பாக்கலாம்", "பாப்போம்", "கேள்வி", "ஷாக்", "அதிர்ச்சி",
        "இதோட முடியல", "வெயிட் பண்ணி", "ஹைலைட்"],
  twist=["ட்விஸ்ட்", "திடீர்*", "அப்போ தான்", "அப்பதான்", "இங்க தான்", "இங்கதான்", "ஆனா அப்போ", "ஷாக்*", "அதிர்ச்சி*",
         "தெரிய வந்துச்சு", "எல்லாமே மாறி"],
  pivot=["ஆனா", "ஆனால்", "பட்", "இருந்தாலும்"],
  story=["அவர்*", "அவன்*", "அவள்*", "அவங்க*", "சொன்னார்*", "சொன்னாங்க", "வயசு*", "மனைவி*", "கணவன்*", "மகன்*", "மகள்*", "அம்மா*",
         "அப்பா*", "குடும்ப*", "பையன்*", "பொண்ணு*", "இறந்து*", "கொலை*", "கல்யாண*", "மேரேஜ்*", "வெட்டிங்*"],
  abstract=["மார்க்கெட்*", "எகானமி*", "கம்பெனி*", "ரெவென்யூ*", "ப்ராஃபிட்*", "பில்லியன்*", "மில்லியன்*", "கோடி*", "லட்சம்*",
            "பர்சன்ட்*", "அரசாங்க*", "கவர்மெண்ட்*", "பாலிசி*", "சிஸ்டம்*", "இண்டஸ்ட்ரி*", "பிசினஸ்*", "விலை*", "டேட்டா*",
            "டாக்ஸ்*", "இன்வெஸ்ட்*", "அசெட்*", "ஸ்பெண்ட்*", "மணி"],
  first=["நான்", "நானே", "எனக்கு", "என்", "என்னோட", "நாங்க", "நாம", "நம்ம", "நமக்கு", "நம்மளோட"],
  second=["நீங்க", "உங்க", "உங்களுக்கு", "உங்களோட", "உங்கள"],
  magn=["கோடி*", "லட்சம்*", "ஆயிரம்*", "மில்லியன்*", "பில்லியன்*", "பர்சன்ட்*", "சதவீத*"],
  sponsor=["ஸ்பான்சர்*", "டிஸ்கிரிப்ஷன்*", "பார்ட்னர்*", "கூப்பன்*", "டிஸ்கவுண்ட்*"],
  cta=["சப்ஸ்கிரைப்*", "லைக்*", "கமெண்ட்*", "ஷேர்*"],
  nextv=["நெக்ஸ்ட் வீடியோ", "அடுத்த வீடியோ", "இந்த வீடியோவ", "நெக்ஸ்ட் டாக்குமெண்டரி", "கிளிக்*", "லிங்க்*"],
  lessons=["பாடம்*", "லெசன்*", "கத்துக்க*", "நமக்கு", "இன்சைட்*"],
  origin=["ஆரம்பத்துல இருந்து", "முதல்ல இருந்து", "இருந்தே ஆரம்பி", "கதை ஆரம்பி", "புரிஞ்சுக்க", "தெரிஞ்சுக்கணும்னா", "பின்னாடி போய்"],
 ),
}


SIG = {
    "ladies_gentlemen": ["ladies and gentlemen"],
    "this_is_where": ["this is where", "that is where", "that's where"],
    "rewind_phrase": ["शुरू से शुरू", "start from the beginning", "ஆரம்பத்துல இருந்து", "இருந்தே ஆரம்பி"],
    "documentary_roadmap": ["in this documentary", "this documentary", "इस डॉक्यूमेंट्री", "இந்த டாக்குமெண்டரி", "keep watching", "just keep watching"],
    "promise_callback": ["we promised", "at the very end", "at the very start", "by the end of this video", "end of this video", "वीडियो के एंड", "கடைசி வரை"],
    "lets_see": ["let's see", "देखते हैं", "पாப்போம்", "பார்க்கலாம்", "பாக்கலாம்", "பாப்போம்"],
}


def tok_match(tok_n, marker):
    if marker.endswith("*"):
        return tok_n.startswith(marker[:-1])
    return tok_n == marker


def find_events(toks, times, markers):
    """return list of times where any marker occurs. toks are normalised tokens; phrase markers matched on joined text."""
    hits = []
    singles = [m for m in markers if " " not in m and not m.endswith("?")]
    phrases = [m for m in markers if " " in m or m.endswith("?")]
    for i, t in enumerate(toks):
        if any(tok_match(t, m) for m in singles):
            hits.append(times[i])
    if phrases:
        # build char offset map on lower raw tokens (keep '?')
        joined, starts = "", []
        for t in RAWL:
            starts.append(len(joined))
            joined += t + " "
        import bisect
        for m in phrases:
            start = 0
            while True:
                j = joined.find(m, start)
                if j < 0:
                    break
                # token boundary at start
                if j == 0 or joined[j - 1] == " ":
                    k = bisect.bisect_right(starts, j) - 1
                    hits.append(times[k])
                start = j + 1
    return sorted(hits)


RAWL = []  # set per video (lowercased raw tokens incl. punctuation)


def merge(ev, gap=4.0):
    out = []
    for t in sorted(ev):
        if not out or t - out[-1] > gap:
            out.append(t)
    return out


def per_min(n, dur):
    return round(n / (dur / 60.0), 2) if dur > 0 else None


def snippet(words, t0, t1, maxw=12):
    ws = [w for t, w in words if t0 <= t < t1 and w != "\u00a7CLIP"]
    return " ".join(ws[:maxw])


def analyse(v):
    global RAWL
    allw = v["words"]
    clips = [t for t, w in allw if w == "\u00a7CLIP"]
    words = [(t, w) for t, w in allw if w != "\u00a7CLIP"]
    lang = v["lang"]
    K = M[lang]
    times = [t for t, _ in words]
    raw = [w for _, w in words]
    RAWL = [w.lower() for w in raw]
    toks = [norm(w) for w in raw]
    t0, t1 = (times[0], times[-1]) if times else (0, 0)
    spoken = max(t1 - t0, 1)
    dur = max(v["duration"], t1)
    r = dict(key=v["key"], channel=v["channel"], video_id=v["vid"], title=v["title"][:90], views=v["views"], lang=lang,
             is_translation=int(v["translation"]), excluded_reason=v["format_note"], source=os.path.basename(v["src"]),
             duration_s=round(dur), words=len(words), wpm=round(len(words) / (spoken / 60.0)),
             avg_chars_per_word=round(sum(len(w) for w in raw) / max(len(raw), 1), 2))
    # sentences
    sents, cur, cur_t = [], [], None
    for t, w in words:
        if not cur:
            cur_t = t
        cur.append(w)
        if w[-1:] in ".?!।" and not re.fullmatch(r"[\d.,]+", w):
            sents.append((cur_t, cur))
            cur = []
    if cur:
        sents.append((cur_t, cur))
    lens = [len(s) for _, s in sents]
    valid = len(sents) >= 20 and statistics.mean(lens) < 35
    r["sentence_metrics_valid"] = int(valid)
    r["avg_sentence_words"] = round(statistics.mean(lens), 1) if valid else ""
    r["pct_sentences_le12"] = round(100 * sum(1 for l in lens if l <= 12) / len(lens), 1) if valid else ""
    # questions
    qmarks = [times[i] for i, w in enumerate(raw) if w.endswith("?")]
    qev = list(qmarks)
    if K["interrog"]:
        qev += find_events(toks, times, K["interrog"])
    qev = merge(qev)
    r["questions"] = len(qev)
    r["q_per_min"] = per_min(len(qev), spoken)
    r["q_first2min_per_min"] = round(sum(1 for t in qev if t < t0 + 120) / 2.0, 2)
    r["qmark_count"] = len(qmarks)
    br = merge(find_events(toks, times, K["bridge"]))
    r["bridges"] = len(br)
    r["bridges_per_min"] = per_min(len(br), spoken)
    # numbers
    numtimes = []
    for i, w in enumerate(raw):
        if re.search(r"\d", w):
            numtimes.append(times[i])
        elif any(tok_match(toks[i], m) for m in K["magn"]):
            if i == 0 or not re.search(r"\d", raw[i - 1]):
                numtimes.append(times[i])
    r["numbers"] = len(numtimes)
    r["numbers_per_min"] = per_min(len(numtimes), spoken)
    r["numbers_first30s"] = sum(1 for t in numtimes if t < 30)
    r["numbers_first60s"] = sum(1 for t in numtimes if t < 60)
    r["numbers_first60s_per_min_vs_overall"] = round(r["numbers_first60s"] / r["numbers_per_min"], 2) if r["numbers_per_min"] else ""
    years = [times[i] for i, w in enumerate(raw) if re.search(r"(?<!\d)(1[6-9]\d\d|20[0-4]\d)(?!\d)", w)]
    r["year_mentions"] = len(years)
    r["years_first30s"] = sum(1 for t in years if t < 30)
    # open loops
    lp = merge(find_events(toks, times, K["loop"]), 3)
    r["open_loops"] = len(lp)
    r["open_loops_per_min"] = per_min(len(lp), spoken)
    r["first_open_loop_s"] = round(lp[0]) if lp else ""
    r["open_loops_first90s"] = sum(1 for t in lp if t < 90)
    pv = find_events(toks, times, K["pivot"])
    r["pivots_per_min"] = per_min(len(pv), spoken)
    tw = merge(find_events(toks, times, K["twist"]), 3)
    r["twist_markers"] = len(tw)
    # re-hooks
    ev = merge(qev + lp + tw + br, 3)
    r["rehook_events"] = len(ev)
    gaps = [b - a for a, b in zip([t0] + ev, ev + [t1])]
    r["rehook_median_gap_s"] = round(statistics.median(gaps), 1) if gaps else ""
    r["rehook_max_gap_s"] = round(max(gaps)) if gaps else ""
    mins = max(int(spoken // 60), 1)
    covered = sum(1 for m in range(mins) if any(t0 + 60 * m <= t < t0 + 60 * (m + 1) for t in ev))
    r["pct_minutes_with_rehook"] = round(100 * covered / mins)
    # twist landing (exclude first 10% = hook, last 5%)
    tw_mid = [t for t in tw if 0.10 * dur < t < 0.95 * dur]
    if tw_mid:
        best, bc = None, -1
        for c in range(10, 86):
            lo, hi = c / 100 * dur, (c + 10) / 100 * dur
            n = sum(1 for t in tw_mid if lo <= t < hi)
            if n > bc:
                best, bc = c + 5, n
        r["twist_peak_window_center_pct"] = best
        r["twist_first_after10pct_pct"] = round(100 * tw_mid[0] / dur)
        r["twist_median_pct"] = round(100 * statistics.median(tw_mid) / dur)
    else:
        r["twist_peak_window_center_pct"] = r["twist_first_after10pct_pct"] = r["twist_median_pct"] = ""
    tww = [times[i] for i, x in enumerate(toks) if x.startswith("twist") or x.startswith("ட்விஸ்ட்") or x.startswith("ट्विस्ट")]
    r["word_twist_first_pct"] = round(100 * tww[0] / dur) if tww else ""
    # origin reset
    org = [t for t in find_events(toks, times, K["origin"]) if t > 15]
    r["origin_reset_s"] = round(org[0]) if org else ""
    # story vs abstract in 15 s windows
    st_ev = find_events(toks, times, K["story"])
    ab_ev = find_events(toks, times, K["abstract"]) + numtimes
    s_w = a_w = 0
    w = t0
    while w < t1:
        s = sum(1 for t in st_ev if w <= t < w + 15)
        a = sum(1 for t in ab_ev if w <= t < w + 15)
        if s >= 2 and s > a:
            s_w += 1
        elif a >= 2 and a > s:
            a_w += 1
        w += 15
    r["story_windows"] = s_w
    r["abstract_windows"] = a_w
    r["story_share"] = round(s_w / (s_w + a_w), 2) if (s_w + a_w) else ""
    fp = find_events(toks, times, K["first"])
    sp = find_events(toks, times, K["second"])
    r["first_person_per_min"] = per_min(len(fp), spoken)
    r["second_person_per_min"] = per_min(len(sp), spoken)
    r["first_person_first60s"] = sum(1 for t in fp if t < 60)
    r["clip_switches_first60s"] = sum(1 for t in clips if t < 60)
    r["clip_switches_total"] = len(clips)
    # question stack: first time 3 question events fall inside 30 s
    qs = ""
    for i in range(len(qev) - 2):
        if qev[i + 2] - qev[i] <= 30:
            qs = round(qev[i])
            break
    r["question_stack_first_s"] = qs
    for name, pats in SIG.items():
        ev_s = merge(find_events(toks, times, pats), 2)
        r["sig_" + name] = len(ev_s)
        r["sig_" + name + "_first_s"] = round(ev_s[0]) if ev_s else ""
    # hook auto flags
    q30 = sum(1 for t in qev if t < 30)
    r["questions_first30s"] = q30
    r["questions_first60s"] = sum(1 for t in qev if t < 60)
    # sponsor / ending
    spn = merge(find_events(toks, times, K["sponsor"]), 20)
    r["sponsor_hits"] = len(spn)
    r["sponsor_first_pct"] = round(100 * spn[0] / dur) if spn else ""
    last = [i for i, t in enumerate(times) if t >= t1 - 90]
    lt = [toks[i] for i in last]
    ltimes = [times[i] for i in last]
    RAWL_full = RAWL
    RAWL = [RAWL_full[i] for i in last]
    r["end_cta"] = int(bool(find_events(lt, ltimes, K["cta"])))
    r["end_next_video"] = int(bool(find_events(lt, ltimes, K["nextv"])))
    r["end_lessons_kw"] = int(bool(find_events(lt, ltimes, K["lessons"])))
    r["end_question_to_viewer"] = int(any(RAWL[i].endswith("?") for i in range(len(RAWL))))
    RAWL = RAWL_full
    r["hook_opening_words"] = snippet(words, 0, 30, 12)
    # deciles for structure
    dec = []
    for d in range(10):
        lo, hi = t0 + spoken * d / 10, t0 + spoken * (d + 1) / 10
        mins_d = spoken / 10 / 60
        dec.append(dict(n=round(sum(1 for t in numtimes if lo <= t < hi) / mins_d, 1),
                        q=round(sum(1 for t in qev if lo <= t < hi) / mins_d, 1),
                        tw=sum(1 for t in tw if lo <= t < hi),
                        y=sum(1 for t in years if lo <= t < hi),
                        s=sum(1 for t in st_ev if lo <= t < hi)))
    r["decile_numbers_per_min"] = " ".join(str(x["n"]) for x in dec)
    r["decile_questions_per_min"] = " ".join(str(x["q"]) for x in dec)
    r["decile_twist_markers"] = " ".join(str(x["tw"]) for x in dec)
    r["decile_year_mentions"] = " ".join(str(x["y"]) for x in dec)
    r["_events"] = dict(q=qev, loops=lp, twist=tw, sponsor=spn, origin=org, years=years)
    r["_words"] = words
    return r


# =====================================================================
# MANUAL CODING (read by a human from the first 30-60 s / last 90 s of each transcript)
# hook types: number shock | date+victim | question | contrast | cold-open story | authority quote | personal confession |
#             on-location immersion | listicle promise | moral line
# =====================================================================
HOOK = {
 "fs_lA_ctAX_REg": "number shock -> contrast (rich vs middle class)",
 "fs_wFbqtMR8pFc": "question about a person (how did X rise) + greeting",
 "fs_v4HZRw1xsL4": "moral line -> date+victim",
 "fs_OSRNg6Bshhg": "listicle promise (viewer address + money range)",
 "fs_YM0XJH2zA0A": "unreadable (ASR failed)",
 "ts_XtvtzFF7-Ac": "news-clip montage -> date + event",
 "ts_tCMzkJxBM5c": "authority quote clip -> superlative claim -> number contrast",
 "ts_U4Kvm8Zt-RU": "authority quote clip -> contrast (dream vs nightmare) -> number",
 "ts_WcckBmkauBQ": "authority quote clip -> date + number shock",
 "ts_e1cwjeP5Ofs": "authority quote clip -> date + historical cold-open story",
 "ts_X7pNbK8ATiE": "dramatised clip -> date + cold-open story",
 "ts_5PyTHJGkYWk": "authority quote clip -> number shock -> contrast",
 "thinkschool_DHzC4VVmolk": "authority quote clips -> number shock",
 "thinkschool_Ub4ZmBuSA7Q": "authority quote clip -> stakes claim",
 "thinkschool_hidRAm8JcFI": "authority quote clip -> paradox/contrast",
 "thinkschool_hjxaqZmvVPA": "number shock (masterclass intro)",
 "thinkschool_mfvOJYW25JQ": "viewer-targeting promise (interview intro)",
 "ph_hseL_dR05PI": "date+victim",
 "ph_E7UK7s1iDEA": "cold-open story (flash-forward, 2nd person)",
 "ph_NQA3QjwKTtw": "date+victim -> promise",
 "ph_9OupjVRj_ds": "cold-open story (common belief -> incident)",
 "ph_SaRvaEi__ng": "cold-open story (flash-forward of the death)",
 "pa_JKn4rXQHTlw": "cold-open story (real incident)",
 "kk_rfc38bcR74E": "on-location immersion (this room is...)",
 "kk_I9r97uKBjuA": "on-location immersion + number shock (life expectancy)",
 "kk_rU4V46zXrQM": "number shock (10 years less) + on-location immersion",
 "kk_RPassbDKT4s": "on-location immersion -> number shock (rainfall)",
 "kk_-ugSZT7LfUQ": "on-location immersion (sensory) -> number",
 "aevytv_4tXPfdbJOQc": "personal story (friend) after banter",
 "aevytv_8YdAAYPfwnI": "cold-open story (personal quest) + promise",
 "aevytv_Cj4TXpb6zzk": "interview/vlog intro",
 "aevytv_Ky4d6rLbOKE": "date + claim fact-check (number contrast)",
 "aevytv_mvod11IL-Zc": "personal confession -> number",
 "dhruvrathee_QsHQxRlBy6Y": "date + cold-open story",
 "dhruvrathee_V2fgXzoj0xg": "date+victim",
 "dhruvrathee_Y7xBrVl82rA": "personal confession",
 "dhruvrathee_foEYL-ElhTc": "authority quote (interview teaser)",
 "dhruvrathee_qWjfDow0xGQ": "personal confession (greeting first)",
 "keerthika_043qBi8qw-Q": "interview teaser",
 "keerthika_0mv0NvErYjY": "number shock (then vs now)",
 "keerthika_VgQMvvwzw5M": "number shock -> contrast (hero vs accused)",
 "keerthika_XsXN_KSTZUE": "object reveal -> number shock",
 "keerthika_xmIGL_KFp0o": "personal confession on location (fear)",
 "willpowerstar_CUz7293f3Tg": "question + number shock",
 "willpowerstar_IJ-fB9gR8hU": "paradox question + promise (in this documentary)",
 "willpowerstar_PDkEmWDDZ5Y": "number shock (638 attempts)",
 "willpowerstar_XFvNd4ozvqk": "personal confession / comparison",
 "willpowerstar_o_Uz60UiTvM": "date + cold-open story",
}
ENDING = {
 "fs_lA_ctAX_REg": "thesis/insight line + generic next-video",
 "fs_wFbqtMR8pFc": "one lesson + aphorism",
 "fs_v4HZRw1xsL4": "moral responsibility + generic next documentary",
 "fs_OSRNg6Bshhg": "list item 9, no wrap",
 "ts_XtvtzFF7-Ac": "thesis + opinion question + like/subscribe + generic next",
 "ts_tCMzkJxBM5c": "thesis/lesson + like/subscribe + generic next",
 "ts_U4Kvm8Zt-RU": "thesis/aphorism + like/subscribe + generic next",
 "ts_WcckBmkauBQ": "thesis + opinion question + like/subscribe + generic next",
 "ts_e1cwjeP5Ofs": "opportunity CTA (form) + like/subscribe + generic next",
 "ts_X7pNbK8ATiE": "lesson + book rec + like/subscribe + generic next",
 "ts_5PyTHJGkYWk": "open question + like/subscribe + hiring form",
 "ph_hseL_dR05PI": "resolution + SPECIFIC next video named",
 "ph_E7UK7s1iDEA": "present-day status + SPECIFIC next video named",
 "ph_NQA3QjwKTtw": "aftermath + SPECIFIC next video named",
 "ph_9OupjVRj_ds": "advice + sponsor + SPECIFIC next video named",
 "ph_SaRvaEi__ng": "sponsor + SPECIFIC next video named",
 "pa_JKn4rXQHTlw": "open question + subscribe + SPECIFIC next video named",
 "kk_rfc38bcR74E": "subject's own words (poem) - emotional close",
 "kk_I9r97uKBjuA": "rhetorical questions to viewer (hope/change)",
 "kk_RPassbDKT4s": "comparison + comment-your-district + subscribe",
 "kk_rU4V46zXrQM": "number recap + effort appeal + suggested video",
 "kk_-ugSZT7LfUQ": "irony/thesis + effort appeal + suggested video",
}


# sponsor read position verified by reading every keyword hit in context (keyword hits about "partners", "discount" etc. removed)
SPONSOR = {
 "ts_XtvtzFF7-Ac": 22, "ts_tCMzkJxBM5c": 17, "ts_U4Kvm8Zt-RU": 22, "ts_WcckBmkauBQ": 22, "ts_e1cwjeP5Ofs": 18, "ts_X7pNbK8ATiE": 24,
 "ts_5PyTHJGkYWk": 13, "thinkschool_DHzC4VVmolk": 20, "thinkschool_Ub4ZmBuSA7Q": 27, "thinkschool_hjxaqZmvVPA": 5, "thinkschool_mfvOJYW25JQ": 5,
 "ph_hseL_dR05PI": 14, "ph_9OupjVRj_ds": 37, "ph_SaRvaEi__ng": 25, "kk_-ugSZT7LfUQ": 24, "kk_rfc38bcR74E": 20,
 "kkEN_-ugSZT7LfUQ": 24, "kkEN_rfc38bcR74E": 20,
 "aevytv_4tXPfdbJOQc": 75, "aevytv_8YdAAYPfwnI": 70, "aevytv_Ky4d6rLbOKE": 71, "aevytv_mvod11IL-Zc": 66,
 "dhruvrathee_V2fgXzoj0xg": 20, "keerthika_XsXN_KSTZUE": 15, "keerthika_xmIGL_KFp0o": 12,
}
TRANSLATED = {"dhruvrathee": "English dub/translation of Hindi original (WPM/sentence metrics not comparable)",
              "keerthika": "mostly English speech auto-captioned in Devanagari script (keyword metrics unreliable)"}


def median(xs):
    xs = [x for x in xs if x not in ("", None)]
    return round(statistics.median(xs), 2) if xs else ""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    vids = load_all()
    rows = [analyse(v) for v in vids]
    for r in rows:
        r["sponsor_first_pct_verified"] = SPONSOR.get(r["key"], "")
        r["source_caveat"] = TRANSLATED.get(r["key"].split("_")[0], "")
        r["hook_type_manual"] = HOOK.get(r["key"].replace("kkEN_", "kk_").replace("fsEN_", "fs_"), "")
        r["ending_manual"] = ENDING.get(r["key"].replace("kkEN_", "kk_").replace("fsEN_", "fs_"), "")
    cols = [c for c in rows[0].keys() if not c.startswith("_")]
    out_csv = os.path.join(RES, "SCRIPT_DECODE_DATA.csv")
    with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print("wrote", out_csv, len(rows), "rows")
    # channel medians (primary, documentary-format rows only)
    metrics = ["duration_s", "wpm", "avg_sentence_words", "pct_sentences_le12", "q_per_min", "q_first2min_per_min", "bridges_per_min",
               "numbers_per_min", "numbers_first60s", "year_mentions", "open_loops_per_min", "open_loops_first90s", "first_open_loop_s",
               "pivots_per_min", "rehook_median_gap_s", "rehook_max_gap_s", "pct_minutes_with_rehook", "twist_peak_window_center_pct",
               "twist_median_pct", "origin_reset_s", "story_share", "first_person_per_min", "second_person_per_min",
               "clip_switches_first60s", "sponsor_first_pct_verified", "end_cta", "end_next_video", "question_stack_first_s",
               "sig_ladies_gentlemen", "sig_this_is_where", "sig_rewind_phrase_first_s", "sig_documentary_roadmap", "sig_promise_callback", "numbers_first30s", "years_first30s"]
    by = defaultdict(list)
    for r in rows:
        if r["is_translation"] or r["excluded_reason"]:
            continue
        by[r["channel"]].append(r)
    tab = open(os.path.join(SCR, "channel_medians.tsv"), "w", encoding="utf-8")
    tab.write("channel\tn\tmedian_views\t" + "\t".join(metrics) + "\n")
    for ch, rs in by.items():
        tab.write(f"{ch}\t{len(rs)}\t{median([r['views'] for r in rs])}\t" + "\t".join(str(median([r[m] for r in rs])) for m in metrics) + "\n")
    tab.close()
    # verification contexts
    ctx = open(os.path.join(SCR, "contexts.txt"), "w", encoding="utf-8")
    for r in rows:
        ws = r["_words"]
        ctx.write(f"\n##### {r['key']} dur={r['duration_s']}\n")
        for name, evs in r["_events"].items():
            if name in ("years",):
                continue
            for t in evs[:40]:
                s = " ".join(w for tt, w in ws if t - 3 <= tt < t + 6)
                ctx.write(f"  [{name} {int(t)//60}:{int(t)%60:02d} {round(100*t/max(r['duration_s'],1))}%] {s}\n")
    ctx.close()
    # per-minute skeleton
    sk = open(os.path.join(SCR, "skeleton.txt"), "w", encoding="utf-8")
    for r in rows:
        ws = r["_words"]
        sk.write(f"\n##### {r['key']} | {r['title']} | dur={r['duration_s']}\n")
        m = 0
        while m * 60 < r["duration_s"]:
            s = " ".join(w for t, w in ws if m * 60 <= t < m * 60 + 60)
            sk.write(f"  [{m:02d}:00] {s[:600]}\n")
            m += 1
    sk.close()
    return rows


if __name__ == "__main__":
    main()
