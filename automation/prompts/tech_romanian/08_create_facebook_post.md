# Create Facebook Post

## Files to Read:
1. `posts/{post_id}_selected_topic.md` - The chosen topic with full details
2. `posts/{post_id}_selected_hook.md` - The winning hook to use as opening
3. `writing_instructions_s3.md` - Writing style guidelines
4. `writing_instructions.md` - Voice characteristics
5. `automation/ai_detection_guidelines.md` - CRITICAL: AI fingerprint elimination rules
6. `automation/ai_detection_guidelines_ro.md` - Romanian-specific AI detection rules

## Task:
Create a complete Facebook post **IN ROMANIAN LANGUAGE** using the selected topic and hook from previous steps.

### 🛑 CRITICAL - FOLLOW THE ANTI-FUCKUP RULES:
**The guidelines from Step 5 (Load Brand Guidelines) include `automation/writing_anti_fuckup_rules.md` - universal principles from real failures.**

**These principles are MANDATORY and override everything else:**
- Statistics must COUNTER fear, not confirm it
- Connector words must match logical relationships (subsets, contrasts, additions)
- Beer test on every sentence (would you say this to a friend?)
- Tense must match reality (ongoing = present, finished = past)
- Engagement is recognition, not performance (no "cine altcineva" questions)
- Credibility before skepticism (sources upfront, not at end)

**Apply the 6 core principles and run the master checklist before finalizing.**

### CRITICAL Instructions:
1. **APPLY the anti-fuckup principles** - Run all checklist items before finalizing
2. **USE THE EXACT HOOK** from `{post_id}_selected_hook.md` as your opening - don't modify it
3. **Follow the writing style** from the guidelines - natural voice, no fluff
4. **MANDATORY: The entire post MUST be written in Romanian**
5. **Base everything on the topic details** from `{post_id}_selected_topic.md`

### MANDATORY Credibility Statement:

**CRITICAL: Every post MUST establish credibility within first 2-3 lines.**

After the hook, you MUST communicate that:
- This is based on real research/reports/data (not made up)
- Full sources and links are available in comments

**The goal:** Reader should know this is real and verifiable BEFORE they invest time reading.

**How to achieve this:**
- Be natural and conversational (not formal announcement)
- Integrate it into the flow (don't break the narrative)
- Make reader curious to check comments for proof
- Use the specific details from your research (location, date, organization name, etc.)

**DON'T:** Copy templates or use formal language
**DO:** Find a natural way to say "this is real, and I can prove it"

**Example thinking process:**
- If story has specific location/date → mention it naturally
- If from official report → weave organization name into narrative
- If recent study → note when it happened
- Always end with some version of "sources/links in comments"

### Facebook Post Structure:
1. **Hook** (USE THE SELECTED HOOK EXACTLY - no changes)
2. **Credibility Statement** (MANDATORY - within first 2-3 lines - establish this is real, sources in comments)
3. **Context** (Bridge from hook to main point - 2-3 lines)
4. **Main Content** (Core message with supporting details - 3-5 paragraphs)
5. **Engagement Element** (Natural question or discussion prompt)
6. **Call to Action** (Simple, clear next step)

### Writing Requirements:
- **Length: MAXIMUM 800 characters** - be ruthlessly concise
- Cut everything that doesn't directly serve the message
- Every sentence must earn its place
- Apply Natural Voice Method from writing guidelines
- Use emojis sparingly and naturally (2-4 max, only if they fit)
- Short paragraphs (1-2 lines) with line breaks
- End with genuine question (not forced engagement bait)
- Include specific data/facts from the research

### CRITICAL - LENGTH DISCIPLINE:
- If it's over 800 characters → CUT MORE
- Remove redundant examples
- Combine sentences where possible
- One powerful insight beats three weak ones
- Facebook attention span = 30 seconds max

### Format Guidelines:
- Start with attention-grabbing first line
- Use line breaks between paragraphs (2-3 lines each)
- Include emojis at natural points, not forced
- Consider using:
  - Lists with emojis as bullets
  - Questions to engage readers
  - Personal anecdotes or examples
  - Statistics or interesting facts

### Quality Checklist:
Before finalizing, ensure:
- [ ] Uses exact hook from {post_id}_selected_hook.md
- [ ] Credibility statement in first 2-3 lines (mentions sources in comments)?
- [ ] Follows natural voice from writing guidelines
- [ ] Based on facts from {post_id}_selected_topic.md
- [ ] No clickbait or manipulation
- [ ] Sounds like a real person wrote it
- [ ] Provides genuine value or insight
- [ ] Respects reader intelligence

### MANDATORY AI Detection Checklist:
Verify these 10 critical points from the AI detection guidelines:
- [ ] NO contrast framing patterns ("It's not about X, it's about Y")
- [ ] NO forced three-item lists ("efficient, effective, reliable")
- [ ] NO rhetorical transition questions ("The catch?", "The brutal truth?")
- [ ] NO corporate -ing verbs (use simple verbs instead)
- [ ] NO hedge phrases ("It's worth considering...")
- [ ] NO formal vocabulary when simple words exist
- [ ] Maximum 2-3 emojis total (not as punctuation)
- [ ] Em dashes used sparingly
- [ ] NO symbolic interpretation or meta-commentary
- [ ] NO fake case studies or generic examples

### The Human Voice Test:
Read the post out loud. Would you actually say this to a friend over coffee? If it sounds like a LinkedIn robot or marketing brochure, rewrite it.

### Hashtag Strategy:
- Use 3-5 relevant hashtags maximum
- Place them at the end of the post
- Mix branded, industry, and trending tags


## Output:
Create the Facebook post and save it as:
`posts/FINAL_{post_id}_facebook.md`

Include:
1. **Main Post Content** (with emojis and formatting)
2. **Hashtags** (3-5 relevant tags)
3. **Sources Section** (for posting in comments) - MANDATORY

### Sources Section Format:

**CRITICAL: Format for FACEBOOK COMMENTS - NO MARKDOWN, plain text only!**

After hashtags, add sources formatted for direct copy-paste to Facebook:

```
---

## Sources (pentru comentarii):

Toate informațiile din acest post provin din surse verificate și rapoarte oficiale:

SURSE PRINCIPALE:

- [Source/Study Name]
[Key details line 1]
[Key details line 2]
Link: [URL]

- [Company/Organization Name]
[Key details]
Link: [URL]

PERSOANE/COMPANII MENȚIONATE (toate verificate):

- [Name] - [Title/Company]
[Brief detail if applicable]
Link: [URL if available]

STATISTICI CHEIE:

- [Stat 1] - Sursa: [Source name]
- [Stat 2] - Sursa: [Source name]

---

Note: Toate numerele, numele, și cazurile sunt verificate și provin din surse oficiale. Acest post nu conține informații inventate sau speculative.
```

**FORMATTING RULES FOR FACEBOOK:**
- NO bold (**text**) - use CAPS for emphasis
- NO markdown bullets - use simple dashes (-)
- NO markdown headers (##) - use CAPS or line breaks
- NO emojis - these look AI-generated
- URLs on their own line with "Link:" prefix
- Group related info together with line breaks
- Easy to read on mobile
- Easy to copy-paste into Facebook comment

**CRITICAL: Extract ALL URLs and sources from the selected topic file.**
- Include direct links to studies, reports, papers mentioned
- Include links to people/companies/organizations mentioned
- Include links to any data sources or research
- Make it ready for Facebook comment field (plain text, no markdown)