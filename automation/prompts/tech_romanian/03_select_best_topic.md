# Select Best Topic for Maximum Facebook Engagement

## Task:
Read ALL the researched topics from Step 2 and select the ONE BEST topic that will generate maximum reach, engagement, and reactions on Facebook.

## Files to Read:
1. `posts/{research_id}_topics.md` - Topics researched in Step 2 (only contains unused topics)

## Selection Framework:

### Phase 1: Deep Analysis of Each Topic
For each of the 10+ topics, evaluate:

#### 1. Emotional Trigger Score (1-10)
- **Anger/Outrage** (9-10): Injustice, unfairness, corporate greed, broken systems
- **Surprise/Shock** (8-9): Counter-intuitive findings, plot twists, unexpected revelations
- **Fear/Concern** (7-8): Threats to safety, money, privacy, future
- **Joy/Inspiration** (6-7): Success stories, breakthroughs, human triumph
- **Sadness/Empathy** (5-6): Loss, struggle, emotional stories
- **Humor/Irony** (4-5): Absurdity, contradictions, "you can't make this up"

#### 2. Relevance Score (1-10)
- **Personal Impact** (9-10): Directly affects daily life, wallet, family
- **Timing** (8-9): Happened in last 48 hours, breaking news, trending NOW
- **Universality** (7-8): Applies to most people, not just niche groups
- **Local Connection** (6-7): Has local angle or regional relevance
- **Seasonal** (5-6): Connects to current season, holiday, or event

#### 3. Shareability Factors (1-10)
- **"Tag a Friend" Potential** (9-10): Natural reason to tag specific people
- **Controversy Without Toxicity** (8-9): Sparks debate but not hatred
- **"I Told You So" Factor** (7-8): Validates existing beliefs
- **Educational Value** (6-7): "Everyone should know this"
- **Social Proof** (5-6): Makes sharer look informed/caring

#### 4. Discussion Potential (1-10)
- **Opinion Diversity** (9-10): Multiple valid viewpoints exist
- **Personal Experience** (8-9): People have stories to share
- **Expertise Display** (7-8): Allows people to show knowledge
- **Question Generation** (6-7): Naturally creates follow-up questions
- **Solution Seeking** (5-6): Community can offer advice

### Phase 2: Facebook-Specific Algorithm Factors

#### Engagement Velocity Predictors:
- Will generate comments in first 10 minutes?
- Will trigger immediate emotional reactions?
- Will people share before fully reading?
- Will create comment threads (replies to replies)?

#### Content Type Advantage:
- Can include compelling visuals?
- Works as both short and long post?
- Mobile-friendly consumption?
- Video/image opportunity?

#### Audience Behavior Patterns:
- Morning scroll-stopper (shocking/urgent)?
- Lunch break discusser (controversial/opinion)?
- Evening sharer (emotional/inspirational)?
- Weekend engager (lifestyle/entertainment)?

### Phase 3: Strategic Scoring Matrix

Calculate composite score for each topic:
```
VIRAL POTENTIAL SCORE =
  (Emotional Trigger × 3) +      // Emotions drive shares
  (Relevance × 2.5) +            // Relevance drives clicks
  (Shareability × 2) +           // Shares expand reach
  (Discussion × 1.5) +           // Comments boost algorithm
  (Algorithm Factors × 1)        // Technical optimization
```

### Phase 4: Final Selection Criteria

Beyond scores, the winning topic must:

1. **Pass the "Mom Test"**: Would your mom react/share this?
2. **Have a Clear Hook**: Can be summarized in one provocative sentence
3. **Avoid Fatigue**: Not overdone in recent weeks
4. **Be Fact-Checkable**: Can withstand scrutiny
5. **Align with Brand**: Doesn't damage credibility

### Phase 5: Winner Validation

The selected topic should trigger at least 3 of these responses:
- "I can't believe this!"
- "Everyone needs to see this"
- "This explains everything"
- "I knew it!"
- "What do you think about this?"
- "This made my day/ruined my day"

## Output:

Create a selection report and save as: `posts/{research_id}_selected_topic_temp.md`

Note: This is a temporary file. The actual post-specific file will be created after post_id generation in Step 4.

Structure:
```markdown
# Selected Topic: [Title]

## Why This Topic Won:
[Detailed explanation of why this topic beats all others based on the scoring framework]

## Scoring Summary:
- Emotional Trigger: X/10 (specify emotion)
- Relevance: X/10
- Shareability: X/10
- Discussion Potential: X/10
- Algorithm Factors: X/10
- **Total Viral Score: XX/50**

## Expected Engagement:
- Primary emotion: [emoji]
- Secondary emotions: [emojis]
- Engagement type: [comments/shares/reactions]

## Full Topic Content:
[Copy the ENTIRE content of this topic from the research file - all the details, statistics, quotes, everything]
```

## Decision Instructions:

1. Read ALL topics from the research file thoroughly - no skimming
2. Score each topic objectively using the framework
3. Select the highest-scoring topic

## After Selection:
Once you've selected the winning topic, append it to the tracking file for human reference:

### Tracking File Creation:
1. Check if `posts/selected_topics.md` exists
2. If it doesn't exist, create it with this header:
```markdown
# Selected Topics History

Track all topics that have been selected for post creation.
```

3. Then append the new topic:
```markdown
## [Current Date]: [Topic Title]
Research ID: {research_id}
Selected: {current_date}
Status: Pending post creation
```

Note: This is just for record-keeping. The topic will be deleted from the research file in Step 4.

Remember: The goal here is ONLY to select the best topic. Don't write hooks, don't create post content, don't write opening lines. Just analyze, score, and select the single best topic for maximum Facebook engagement.