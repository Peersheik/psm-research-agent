# FirstSelfie Team Guide — PSM skills எப்படி use பண்றது

Terminal தெரியாதவங்களுக்கும் புரியிற மாதிரி எழுதியிருக்கு. ஒரு தடவை setup பண்ணா போதும்.

---

## 1. ஒரு தடவை மட்டும் — Setup (5 நிமிஷம்)

**தேவையானது:** Claude Code (Claude desktop app-ல "Code" tab, அல்லது Claude Code app) + உங்க Claude account. Git தேவையில்லை.

**Step 1.** Claude Code-ஐ திறங்க.
**Step 2.** இந்த message-ஐ அப்படியே copy பண்ணி paste பண்ணுங்க:

> Please install the FirstSelfie PSM skills from https://github.com/Peersheik/psm-research-agent using its install script (install.ps1 on Windows, install.sh on Mac), then tell me when it's done.

**Step 3.** Claude permission கேட்டா **Allow** click பண்ணுங்க.
**Step 4.** "Done" வந்ததும் Claude Code-ஐ **close பண்ணி மறுபடி திறங்க**.
**Step 5.** Check பண்ண: `/psm` type பண்ணுங்க — `psm-documentary`, `psm-ideation-agent`, `psm-research-agent`, `psm-script-agent` நாலும் list-ல வரணும்.

> Terminal தெரிஞ்சவங்களுக்கு (optional):
> Windows PowerShell: `irm https://raw.githubusercontent.com/Peersheik/psm-research-agent/main/install.ps1 | iex`
> Mac: `curl -fsSL https://raw.githubusercontent.com/Peersheik/psm-research-agent/main/install.sh | bash`

**Update வரும்போது:** அதே Step 2 message-ஐ மறுபடி paste பண்ணுங்க. பழைய version `_archive`-க்கு போகும், எதுவும் delete ஆகாது.

---

## 2. எல்லாரும் ஒரே folder-ல வேலை பண்ணணும் (ரொம்ப முக்கியம்)

Skills ஒரு **project folder**-ஐ தேடும் — அதுக்குள்ள `IDEATION`, `RESEARCH`, `SCRIPTING` மூணு folders இருக்கணும். அந்த folder-லதான் எல்லா research, claims.csv, script files save ஆகும்.

ஒவ்வொருத்தரும் தனித்தனி folder-ல வேலை பண்ணா, ஒருத்தர் பண்ண research இன்னொருத்தருக்கு தெரியாது. அதனால:

**பரிந்துரை — Google Drive shared folder:**
1. Owner, Google Drive-ல `FirstSelfie_DOCUMENTARY` folder-ஐ (உள்ள `IDEATION`, `RESEARCH`, `SCRIPTING`) team-க்கு share பண்ணணும்.
2. ஒவ்வொரு teammate-உம் **Google Drive for desktop** install பண்ணி, அந்த folder அவங்க computer-ல தெரியும்படி வைக்கணும்.
3. Claude Code-ல அந்த folder-ஐ திறந்து (File → Open folder / "Select folder") வேலை ஆரம்பிக்கணும்.

இப்படி பண்ணா:
- `PROJECTS.md` — எல்லாருக்கும் ஒரே board: எந்த video எந்த stage-ல இருக்கு.
- `RESEARCH/LIBRARY.md` — ஏற்கனவே research பண்ணது, "NOT PROVEN" claims — யாரும் மறுபடி பண்ண வேண்டாம்.
- `STATUS.md` — ஒருத்தர் நிறுத்தின இடத்துல இருந்து இன்னொருத்தர் `continue` பண்ணலாம்.

⚠️ ஒரே topic-ஐ இரண்டு பேர் ஒரே நேரத்துல run பண்ணாதீங்க — files ஒன்னுக்கொன்னு overwrite ஆகலாம். `PROJECTS.md`-ல `owner` column-ல உங்க பேர் போட்டுட்டு ஆரம்பிங்க.

---

## 3. தினமும் use பண்றது

| நீங்க type பண்றது | என்ன நடக்கும் |
|---|---|
| `/psm-documentary Pongal 2027` | முழு pipeline: idea → research → script. இரண்டு இடத்துல நின்னு உங்ககிட்ட கேட்கும் |
| `/psm-documentary status` | எல்லா videos-உம் எந்த stage-ல இருக்கு |
| `/psm-documentary continue pongal-2027` | நின்ன இடத்துல இருந்து தொடரும் |
| `/psm-ideation-agent <topic>` | Angle மட்டும் கண்டுபிடிக்க |
| `/psm-research-agent <slug>` | Research மட்டும் |
| `/psm-script-agent <slug>` | Script மட்டும் |

**AI நிறுத்தி கேட்கும் இரண்டு இடம் — இது உங்க team-ஓட முடிவு:**
1. **Angle pick:** 3 angles காட்டும் — ஒன்னை தேர்ந்தெடுங்க (அல்லது "எதுவும் வேண்டாம், இப்படி மாத்து" சொல்லுங்க).
2. **Story approve:** script-ஓட hook, reveal, முடிவு காட்டும் — OK சொல்லுங்க அல்லது மாற்றம் சொல்லுங்க.

**Research "angle dead" சொன்னா:** அது தோல்வி இல்ல — video எடுக்கிறதுக்கு முன்னாடியே தப்பான claim பிடிபட்டிருக்கு. Ideation-க்கு திரும்பிப் போங்க.

---

## 4. Script-ல இந்த symbols-ஓட அர்த்தம்

| Symbol | அர்த்தம் | Video-ல சொல்லலாமா? |
|---|---|---|
| ✅ | Primary source திறந்து பார்த்து, exact quote + page இருக்கு | ஆம் |
| ⚠️ | Weak source (news, company PR) | "…sollraanga" / "according to…" சேர்த்துதான் |
| 🔍 | Source இருக்கு, இன்னும் திறக்கல | இல்ல |
| ❌ | Proof இல்ல / தப்பு | ஒருபோதும் இல்ல |

Script-ல ஒவ்வொரு fact பக்கத்துலயும் `[C07]` மாதிரி tag இருக்கும் — அது `claims.csv`-ல எந்த row-ன்னு காட்டும். Checker ❌ அல்லது tag இல்லாத number-ஐ விடாது.

---

## 5. தெரிஞ்சுக்க வேண்டியவை

- **Claude account:** ஒவ்வொருத்தருக்கும் Claude Code access வேணும். Monitor agents, deep research நிறைய usage எடுக்கும் — usage limit வந்தா கொஞ்ச நேரம் கழிச்சு `continue` பண்ணுங்க, `STATUS.md` எல்லாத்தையும் நினைவு வச்சிருக்கும்.
- **YouTube view counts:** optional. Python + `yt-dlp` இருந்தா real views வரும்; இல்லைன்னா web search வச்சு approximate-ஆ சொல்லும்.
- **Captcha / login pages** (GeM போன்றவை): AI அதை solve பண்ணாது — அது உங்ககிட்ட கேட்கும், நீங்க browser-ல திறந்து save பண்ணுங்க.
- **Repo public:** இந்த GitHub repo எல்லாருக்கும் தெரியும். Unreleased video ideas, research files-ஐ இந்த repo-ல போடாதீங்க — அது shared Drive folder-ல மட்டும்.
- **Problem வந்தா:** Claude-கிட்டயே கேளுங்க: "The psm skill stopped with this error: …, what should I do?" — அல்லது owner-கிட்ட screenshot அனுப்புங்க.
