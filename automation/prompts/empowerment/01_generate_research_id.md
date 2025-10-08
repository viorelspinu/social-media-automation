# Generate Research ID

## Task:
Generate a unique research ID for a new batch of topic research. This ID will identify the collection of 10+ topics we'll research, from which we'll create multiple posts.

## Research ID Requirements:
- Must describe the research theme/focus
- Use lowercase letters, numbers, and underscores only
- Maximum 50 characters
- Should be meaningful (not random)
- Format: `[theme]_[date]` or `[theme]_[modifier]_[date]`
- Include today's date: {current_date}

## Guidelines:
1. Think about the broad research theme (AI, tech, innovation, ML, automation, etc.)
2. Create a descriptive ID that captures this research batch
3. Add today's date in YYYYMMDD format
4. Keep it short but descriptive

## Output:
Save the research ID to: `posts/current_research_id.txt`

Write ONLY the research ID, nothing else. One line, no explanation.

Example formats (create your own based on research focus):
- ai_trends_{current_date}
- tech_innovation_{current_date}
- ml_advances_{current_date}
- automation_news_{current_date}

This research ID will be used for:
- {research_id}_topics.md (contains 10+ researched topics)
- Multiple posts will be created from this single research batch