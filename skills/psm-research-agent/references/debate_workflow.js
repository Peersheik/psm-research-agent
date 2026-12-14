export const meta = {
  name: 'psm-research-agent',
  description: 'PSM Research Agent: ~100-agent scout, contradiction angle, persona debate, cross-verify, uniqueness verdict for a documentary topic',
  whenToUse: 'Deep proven research on a FirstSelfie documentary topic',
  phases: [
    { title: 'Scout', detail: '10 agents search the internet in different ways' },
    { title: 'Hidden', detail: '20 crazy-connection hunters dig hidden facts + 1 connector links them' },
    { title: 'DarkMarket', detail: '12 deep-research agents follow the money/mechanism 3 hops deep to primary documents' },
    { title: 'Novelty', detail: '3 audience judges drop every fact a normal viewer already knows' },
    { title: 'Angle', detail: '3 angle hunters + 1 judge pick the contradiction and claims' },
    { title: 'Debate', detail: '12 opposer personas vs defender, multiple rounds' },
    { title: 'Cross-verify', detail: '3 fact-checkers per surviving claim' },
    { title: 'Verdict', detail: 'uniqueness check + final verdict' },
  ],
}

const TOPIC = (args && args.topic) || 'UNKNOWN TOPIC'
const TODAY = (args && args.today) || 'today'
const ROUNDS = Math.max(1, Math.min(5, (args && args.rounds) || 2))
const ANGLE = (args && args.angle) || ''

const RULES = `HARD RULES: (1) Every factual claim needs a real clickable source URL you actually found; no URL = not a fact. (2) Baseline rule: a spike only counts if compared with a normal day/month, same company, same year. (3) Read the fine print of each number (period, scope, causes). (4) India/Tamil Nadu first; label US/global data. Consider the Tamil calendar (Thai, Margazhi, Aadi, Pongal, Diwali). (5) Label company PR data as "company says". (6) Never invent; say "no data exists" when so. (7) Simple language. Today is ${TODAY}. Topic: "${TOPIC}". Audience: FirstSelfie, a Tamil + English YouTube documentary channel that breaks crowd beliefs with data.${ANGLE ? ' Picked angle to test (prove OR kill): "' + ANGLE + '".' : ''}`

const SCOUTS = [
  ['crowd', 'CROWD MAP: what do existing YouTube videos, documentaries, news and media already say about this topic? List the most common belief/angle, top competing videos with view counts (search YouTube; you may run `python -m yt_dlp "ytsearch20:<query>" --flat-playlist --print "%(view_count)s | %(title)s | %(channel)s"`), and what angle NOBODY covers.'],
  ['trends', 'TRENDS: Google Trends (India and Tamil Nadu) timing for the topic and related searches; when does interest really peak? Any seasonality that contradicts the crowd belief? (use pytrends if it is installed; otherwise say Trends was not pulled.)'],
  ['news', 'NEWS: Indian and Tamil Nadu news reports with specific numbers, dates, cases.'],
  ['academic', 'ACADEMIC: peer-reviewed studies (PubMed, journals, NBER, SSRN) with exact numbers and what they really measured.'],
  ['filings', 'MONEY / COMPANY FILINGS: which companies earn from this topic? SEC 10-K, BSE/NSE filings, earnings-call quotes, quarterly seasonality, marketing spend, revenue.'],
  ['govdata', 'INDIA GOVERNMENT DATA: RBI, NPCI, NCRB, MoRTH, state excise (TASMAC etc.), census, ICMR, budget documents. Monthly/seasonal numbers with baselines.'],
  ['social', 'SOCIAL VOICES: Reddit threads, LinkedIn posts by insiders, Substack/newsletters, consumer complaints, court cases (Indian Kanoon, LiveLaw). Real insider quotes with URLs.'],
  ['history', 'HISTORY: past cases, origin of the belief, how it was manufactured or marketed, famous scandals.'],
  ['global', 'GLOBAL COMPARISON: how other countries behave on this topic; what is different in India / Tamil Nadu.'],
  ['future', 'FUTURE: what will happen next (next 1-12 months from today): scheduled dates, policy deadlines, product launches, prediction markets; what can we predict with evidence?'],
]

const PERSONAS = [
  'Tamil village viewer who thinks this is foreign nonsense',
  'Chennai IT employee who has seen it all on Instagram',
  'economist who checks baselines and seasonality',
  'lawyer worried about defamation and unprovable accusations',
  'doctor/scientist who checks causation and study design',
  'statistician who attacks cherry-picking, sample size and correlation vs causation',
  'industry insider who works in the business being criticised',
  'rival YouTuber who says this angle is already done',
  'fact-checker journalist who opens every link',
  'Gen-Z Instagram viewer who says "so what, why should I care"',
  'conservative Tamil elder who sees it through culture, panchangam, Thai/Margazhi/Aadi',
  'corporate PR spokesperson defending the companies',
]

const SCOUT_SCHEMA = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      fact: { type: 'string' }, number: { type: 'string' }, baseline: { type: 'string' }, url: { type: 'string' }, strength: { type: 'string', enum: ['strong', 'company-data', 'weak'] },
    }, required: ['fact', 'url', 'strength'] } },
    crowd_belief: { type: 'string' },
    missed_angle: { type: 'string' },
  },
  required: ['findings'],
}

const ANGLE_SCHEMA = {
  type: 'object',
  properties: {
    angle: { type: 'string', description: 'crowd belief -> our contradiction, one line' },
    why_unique: { type: 'string' },
    claims: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string' }, claim: { type: 'string' }, proof: { type: 'string' }, url: { type: 'string' },
    }, required: ['id', 'claim', 'proof'] } },
  },
  required: ['angle', 'claims'],
}

const ATTACK_SCHEMA = {
  type: 'object',
  properties: {
    attacks: { type: 'array', items: { type: 'object', properties: {
      claim_id: { type: 'string' }, questions: { type: 'array', items: { type: 'string' } }, counter_evidence: { type: 'string' }, url: { type: 'string' }, verdict: { type: 'string', enum: ['DESTROYED', 'WEAK', 'SURVIVES'] },
    }, required: ['claim_id', 'questions', 'verdict'] } },
  },
  required: ['attacks'],
}

const DEFENSE_SCHEMA = {
  type: 'object',
  properties: {
    claim_id: { type: 'string' },
    status: { type: 'string', enum: ['DEFENDED', 'REFRAMED', 'CONCEDED'] },
    new_claim: { type: 'string', description: 'the claim as it now stands (reframed if needed)' },
    answer: { type: 'string' },
    proof: { type: 'string' },
    url: { type: 'string' },
    on_camera_sentence: { type: 'string' },
  },
  required: ['claim_id', 'status', 'new_claim', 'answer'],
}

const VERIFY_SCHEMA = {
  type: 'object',
  properties: { refuted: { type: 'boolean' }, reason: { type: 'string' }, checked_url: { type: 'string' } },
  required: ['refuted', 'reason'],
}

// Hidden-fact hunters: each connects the topic to an UNEXPECTED domain. Topic-agnostic lenses.
const HUNTERS = [
  ['births', 'BIRTHS: connect the topic to birth rates, sex ratio at birth, fertility, infant/child deaths, birth defects, stillbirths (NFHS, SRS, Census, HMIS).'],
  ['deaths', 'DEATHS & DISEASE: connect it to death rates, rare/genetic diseases, disability, hospital burden, life expectancy (ICMR, Lancet, WHO, NCRB).'],
  ['money', 'MONEY TRAIL: who earns or loses money from this topic (companies, contractors, platforms, insurers, hospitals, lawyers, landowners, the state). Exact rupee figures from filings, budgets or price lists.'],
  ['property', 'PROPERTY, LAND & ASSETS: who owns or gains land, assets, licences or inheritance because of this topic; succession, land-use or asset-transfer effects.'],
  ['power', 'POWER & POLITICS: which parties, institutions, states or interest groups gain or lose; what is the political subtext and timing (elections, budgets, bills)?'],
  ['religion', 'UNEQUAL IMPACT: does this hit different regions, classes, communities or genders differently? Who is exempt? Hidden double standards.'],
  ['caste', 'SOCIAL STRUCTURE: link to caste, class, family, community or social-status dynamics where sourced data exists (never stereotype a community).'],
  ['women', 'WOMEN & CHILDREN: how this topic specifically affects women and children (work, safety, health, money, education), with official data.'],
  ['history', 'HIDDEN HISTORY: royal dynasties, famous people, colonial laws, ancient texts, Tamil Sangam/kings, origins nobody tells.'],
  ['global', 'SHOCKING GLOBAL CONTRAST: countries/communities with the most extreme numbers and what happened to them (bans, disease spikes, reversals).'],
  ['science', 'COUNTER-EVIDENCE: evidence that goes AGAINST the popular story (effect smaller/bigger than people think, absolute vs relative numbers, the baseline everyone skips).'],
  ['tech', 'TECH & DATA: apps, algorithms, platforms or data collection quietly changing behaviour around this topic.'],
  ['cinema', 'POP CULTURE: Tamil/Indian cinema, serials, songs that normalised or attacked it; how culture shaped the belief.'],
  ['future', 'FUTURE SHOCK: what happens in 5-20 years if the current trend continues or reverses; evidence-based projections only.'],
  ['insider', 'INSIDER VOICES: practitioners, officials, employees, auditors, former staff: real on-record quotes with URLs.'],
  ['court', 'COURT RECORDS: Indian Kanoon / LiveLaw cases that reveal surprising real stories linked to the topic.'],
  ['numbers', 'ODD NUMBERS: the single most surprising statistic anywhere on this topic, plus its baseline.'],
  ['contradiction', 'HYPOCRISY: where the same society/government/company says one thing and does the opposite.'],
  ['migration', 'ELSEWHERE: other states, countries or the Tamil diaspora: same issue, different rules or outcomes.'],
  ['wildcard', 'WILD CARD: think like nobody else. Find a connection no creator would predict (animals, economics, sports, war, climate). It must still be sourced.'],
]
const HIDDEN_SCHEMA = {
  type: 'object',
  properties: { hidden: { type: 'array', items: { type: 'object', properties: {
    fact: { type: 'string' }, why_shocking: { type: 'string' }, connection: { type: 'string', description: 'how it links to the topic' }, number: { type: 'string' }, baseline: { type: 'string' }, url: { type: 'string' }, strength: { type: 'string', enum: ['strong', 'company-data', 'weak'] },
  }, required: ['fact', 'connection', 'url', 'strength'] } } },
  required: ['hidden'],
}

// ---------- 1. SCOUT ----------
phase('Scout')
const scouted = (await parallel(SCOUTS.map(([key, task]) => () =>
  agent(`${RULES}\n\nYou are a research scout. ${task}\nSearch widely with live web search and fetch pages. Return 6-15 findings.`,
    { label: `scout:${key}`, phase: 'Scout', schema: SCOUT_SCHEMA })
    .then(r => r && { key, ...r })))).filter(Boolean)
log(`Scout: ${scouted.length}/${SCOUTS.length} scouts returned ${scouted.reduce((n, s) => n + s.findings.length, 0)} findings`)

// ---------- 1b. HIDDEN FACTS (crazy connections) ----------
phase('Hidden')
const basics = JSON.stringify(scouted.map(s => ({ key: s.key, crowd_belief: s.crowd_belief, top: s.findings.slice(0, 5) })))
const hunted = (await parallel(HUNTERS.map(([key, task]) => () =>
  agent(`${RULES}\n\nWhat the scouts already know (do NOT repeat it):\n${basics}\n\nYou are a HIDDEN-FACT HUNTER. Be crazy in thinking but strict in proof. ${task}\nFind 3-8 facts that a normal creator would NEVER think to connect to this topic, that would make a viewer say "what?!". Each needs a real URL and a baseline. No URL = do not include.`,
    { label: `hidden:${key}`, phase: 'Hidden', schema: HIDDEN_SCHEMA })
    .then(r => r && { key, ...r })))).filter(Boolean)
log(`Hidden: ${hunted.length}/${HUNTERS.length} hunters returned ${hunted.reduce((n, h) => n + h.hidden.length, 0)} hidden facts`)
const connections = await agent(`${RULES}\n\nHidden facts:\n${JSON.stringify(hunted)}\n\nYou are the CONNECTOR. Link these facts into 3-5 surprising CHAINS (A leads to B leads to C) that nobody would predict, e.g. "rule -> births -> disease -> money -> who profits". Rank by shock value x proof strength. Keep every URL.`,
  { label: 'hidden:connector', phase: 'Hidden' })

// ---------- 1c. DARK MARKET (deep research, third-eye) ----------
// The hidden BUSINESS MODEL and MECHANISM behind any topic, from primary documents (first used for Quitter's Day).
phase('DarkMarket')
const DARK = [
  ['profit-yes', 'Who MAKES money if this belief/policy/trend wins? Name companies/sectors, how (revenue line, product), with filings, earnings calls, price lists.'],
  ['profit-no', 'Who LOSES money or power if it wins, and who quietly profits from the status quo? Name them with sources.'],
  ['mechanism', 'The invisible MECHANISM: what actually happens step by step behind the scenes that the public never sees (e.g. revenue that depends on customers not using what they paid for).'],
  ['industry', 'INSIDER INDUSTRY ECONOMICS: the businesses wrapped around this topic (suppliers, platforms, middlemen, service providers, regulators' licensees). Pricing, filters, revenue, what they quietly push.'],
  ['timing', 'TIMING: why NOW? What else happened in the same weeks/months (elections, bills, budgets, campaigns, lobbying, funding) that the crowd did not connect?'],
  ['primary', 'PRIMARY DOCUMENTS ONLY: read the actual Act/bill/order/report/data table (India Code, sci.gov.in, PRS, Lok/Rajya Sabha Q&A, NFHS/Census tables, RTI replies). Find a line inside them that news never quoted.'],
  ['parliament', 'Parliament/Assembly questions and answers, RTI replies, committee reports on this topic: numbers the government admitted but nobody reported.'],
  ['psychology', 'BEHAVIOUR & PSYCHOLOGY research: why people really do this (not the stated reason); studies that show the opposite of the popular explanation.'],
  ['reverse', 'REVERSE THE BELIEF: assume the popular view is backwards. Search for the strongest sourced evidence that it is. Report what survives.'],
  ['abroad', 'WHAT HAPPENED WHERE THIS WAS ALREADY DONE: countries/states that already changed this policy or went through this. What unintended consequences (black market, workaround, migration, crime, cost) followed? Sources.'],
  ['data-dig', 'RAW DATA DIG: open a dataset (NFHS/LASI/Census/SRS/NCRB/state tables, Kaggle, data.gov.in) and compute or extract a figure no article has published. Show the table/link and calculation.'],
  ['tamil-deep', 'TAMIL DEEP: Tamil-language sources (Tamil newspapers, Tamil Wikipedia, Tamil forums, court cases from Madras HC, Tamil literature/Sangam) with a fact unknown outside Tamil Nadu.'],
]
const dark = (await parallel(DARK.map(([key, task]) => () =>
  agent(`${RULES}

Already known (do NOT repeat):
${basics}

You are a DEEP-RESEARCH agent. Method: (1) write 5+ different search queries, including unusual ones; (2) open sources and FOLLOW their citations at least 3 hops to the primary document (filing, act text, dataset, judgment, study); (3) keep only facts that would surprise an educated Indian reader. Task: ${task}
Return 3-8 facts.`,
    { label: `dark:${key}`, phase: 'DarkMarket', schema: HIDDEN_SCHEMA })
    .then(r => r && { key, ...r })))).filter(Boolean)
log(`DarkMarket: ${dark.length}/${DARK.length} agents returned ${dark.reduce((n, h) => n + h.hidden.length, 0)} facts`)

// ---------- 1d. NOVELTY FILTER ----------
phase('Novelty')
const pool = [...hunted, ...dark].flatMap(h => h.hidden.map((f, i) => ({ id: `${h.key}-${i}`, ...f })))
const JUDGES = ['an ordinary Tamil Nadu viewer who watches Tamil news and YouTube', 'an educated Chennai professional who reads The Hindu and follows creators', 'a rival documentary YouTuber who has already researched this topic']
const NOVELTY_SCHEMA = { type: 'object', properties: { known_ids: { type: 'array', items: { type: 'string' } }, top_ids: { type: 'array', items: { type: 'string' }, description: 'the 10 most jaw-dropping unknown facts' } }, required: ['known_ids', 'top_ids'] }
const votes = (await parallel(JUDGES.map((j, i) => () =>
  agent(`Facts:
${JSON.stringify(pool.map(f => ({ id: f.id, fact: f.fact })))}

You are ${j}. List the ids of facts you (or most people like you) ALREADY know or have seen in videos/news (known_ids). Be strict: anything already covered by the top videos/news in the crowd map, common-knowledge facts and the basic news are KNOWN. Then pick the 10 most jaw-dropping facts you did NOT know (top_ids).`,
    { label: `novelty:${i + 1}`, phase: 'Novelty', schema: NOVELTY_SCHEMA })))).filter(Boolean)
const knownCount = {}, topCount = {}
votes.forEach(v => { v.known_ids.forEach(id => knownCount[id] = (knownCount[id] || 0) + 1); v.top_ids.forEach(id => topCount[id] = (topCount[id] || 0) + 1) })
const novel = pool.filter(f => (knownCount[f.id] || 0) < 2).sort((a, b) => (topCount[b.id] || 0) - (topCount[a.id] || 0))
log(`Novelty: ${pool.length} facts -> ${novel.length} unknown to most viewers (dropped ${pool.length - novel.length} already-known)`)
const dossier = JSON.stringify({ scouted_summary: basics, novel_facts: novel, connections })

// ---------- 2. ANGLE ----------
phase('Angle')
const LENSES = ['the most shocking hidden-fact CHAIN from the connector (lead with what nobody predicted)', 'the crowd belief vs the date/number they miss', 'the hidden money trail: who earns when people believe this', 'the Tamil/Indian twist that breaks the global story']
const angles = (await parallel(LENSES.map((lens, i) => () =>
  agent(`${RULES}\n\nResearch dossier:\n${dossier}\n\nYou are angle hunter #${i + 1}. Lens: ${lens}. Propose the strongest CONTRADICTION angle (everyone follows one path, we prove the opposite) and 6-8 provable claims built only from the dossier's sourced findings. At least 6 of the claims MUST come from novel_facts (facts most viewers do not know); basic news may appear in at most 1 claim.`,
    { label: `angle:${i + 1}`, phase: 'Angle', schema: ANGLE_SCHEMA })))).filter(Boolean)
const chosen = await agent(`${RULES}\n\nThree proposed angles:\n${JSON.stringify(angles)}\n\nYou are the judge. Pick the most unique, most provable, most viral angle (graft the best claims from the others). Prefer the angle built on hidden facts nobody predicted; at least 6 claims must come from novel_facts; reject angles built on things viewers already know. Output the final angle and 6-8 claims with ids C1..C8, each with its best proof and URL.`,
  { label: 'angle:judge', phase: 'Angle', schema: ANGLE_SCHEMA })
let claims = chosen.claims
log(`Angle: ${chosen.angle}`)

// ---------- 3. DEBATE ----------
const debateLog = []
for (let round = 1; round <= ROUNDS; round++) {
  phase('Debate')
  const live = JSON.stringify(claims)
  const attacks = (await parallel(PERSONAS.map((p, i) => () =>
    agent(`${RULES}\n\nAngle: ${chosen.angle}\nClaims:\n${live}\n\nDEBATE ROUND ${round}. You are the OPPOSER, persona: ${p}. Attack every claim like a real tough human: 2-4 pointed questions per claim from your persona's perspective, and do live research to find COUNTER-EVIDENCE with URLs. ${round > 1 ? 'Previous rounds already raised some points; find NEW angles of attack.' : ''} Verdict per claim: DESTROYED / WEAK / SURVIVES.`,
      { label: `R${round}:oppose:${i + 1}`, phase: 'Debate', schema: ATTACK_SCHEMA })
      .then(r => r && { persona: p, ...r })))).filter(Boolean)

  const byClaim = claims.map(c => ({ c, hits: attacks.flatMap(a => a.attacks.filter(x => x.claim_id === c.id).map(x => ({ persona: a.persona, ...x }))) }))
  const defenses = (await parallel(byClaim.map(({ c, hits }) => () =>
    agent(`${RULES}\n\nAngle: ${chosen.angle}\nClaim ${c.id}: ${c.claim}\nCurrent proof: ${c.proof} ${c.url || ''}\n\nAttacks from ${hits.length} opposers this round:\n${JSON.stringify(hits)}\n\nYou are the DEFENDER. Do fresh live research to answer the strongest questions. Be honest: DEFENDED (with better proof), REFRAMED (narrow the claim to what is provable), or CONCEDED (drop it). Give one simple on-camera sentence that survives.`,
      { label: `R${round}:defend:${c.id}`, phase: 'Debate', schema: DEFENSE_SCHEMA })
      .then(d => d && { ...d, destroyed_votes: hits.filter(h => h.verdict === 'DESTROYED').length, attackers: hits.length })))).filter(Boolean)

  debateLog.push({ round, attacks, defenses })
  claims = defenses.filter(d => d.status !== 'CONCEDED').map(d => ({ id: d.claim_id, claim: d.new_claim, proof: d.proof || '', url: d.url || '', on_camera: d.on_camera_sentence || '' }))
  log(`Round ${round}: ${defenses.filter(d => d.status === 'DEFENDED').length} defended, ${defenses.filter(d => d.status === 'REFRAMED').length} reframed, ${defenses.filter(d => d.status === 'CONCEDED').length} conceded; ${claims.length} claims live`)
  if (!claims.length) break
}

// ---------- 4. CROSS-VERIFY ----------
phase('Cross-verify')
const verified = await pipeline(claims, c =>
  parallel([0, 1, 2].map(k => () =>
    agent(`${RULES}\n\nClaim: ${c.claim}\nProof: ${c.proof} ${c.url}\n\nYou are independent fact-checker #${k + 1}. Open the source URL(s) and try to REFUTE the claim: does the source really say this number, period and scope? Default to refuted=true if the source cannot be opened or does not support it.`,
      { label: `verify:${c.id}:${k + 1}`, phase: 'Cross-verify', schema: VERIFY_SCHEMA })))
    .then(vs => { const v = vs.filter(Boolean); return { ...c, checks: v, verdict: v.filter(x => !x.refuted).length >= 2 ? 'KEEP' : (v.filter(x => !x.refuted).length === 1 ? 'LABEL' : 'DROP') } }))

// ---------- 5. UNIQUENESS + VERDICT ----------
phase('Verdict')
const uniqueness = await agent(`${RULES}\n\nAngle: ${chosen.angle}\n\nCheck uniqueness: search YouTube (python -m yt_dlp "ytsearch30:<query>" --flat-playlist --print "%(view_count)s | %(title)s | %(channel)s"), news and documentaries for this EXACT angle in English and Tamil. Report the closest existing videos with view counts and say clearly whether the angle is unique.`,
  { label: 'uniqueness', phase: 'Verdict' })

const agentsUsed = SCOUTS.length + hunted.length + 1 + dark.length + votes.length + LENSES.length + 1 + debateLog.reduce((n, r) => n + r.attacks.length + r.defenses.length, 0) + verified.filter(Boolean).length * 3 + 1
log(`Total agents used: ~${agentsUsed}`)

return {
  topic: TOPIC,
  angle: chosen.angle,
  why_unique: chosen.why_unique,
  uniqueness,
  claims: verified.filter(Boolean),
  dropped: debateLog.flatMap(r => r.defenses.filter(d => d.status === 'CONCEDED').map(d => ({ round: r.round, claim_id: d.claim_id, reason: d.answer }))),
  debate: debateLog.map(r => ({ round: r.round, defenses: r.defenses, top_attacks: r.attacks.flatMap(a => a.attacks.filter(x => x.verdict !== 'SURVIVES').map(x => ({ persona: a.persona, ...x }))).slice(0, 40) })),
  scout_findings: scouted,
  hidden_facts: hunted,
  dark_market: dark,
  novel_facts: novel,
  connections,
  agents_used: agentsUsed,
}
