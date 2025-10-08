# Generate Post ID

## Task:
Generate a unique post ID for the specific topic selected in Step 3. This ID will identify this particular post created from the research batch.

## Files to Read:
1. `posts/{research_id}_selected_topic_temp.md` - The selected topic details

## Post ID Requirements:
- Must be specific to the selected topic
- Use lowercase letters, numbers, and underscores only
- Maximum 50 characters
- Should be meaningful and descriptive of the topic
- Format: `[topic_keyword]_[modifier]_[date]` or `[topic_keyword]_[version]`
- Different from the research_id (more specific)

## Post ID Validation:
Before saving, validate that your generated post_id:
1. Contains only lowercase letters (a-z), numbers (0-9), and underscores (_)
2. Does NOT contain spaces, hyphens, or special characters
3. Is between 10 and 50 characters long
4. Starts with a letter, not a number
5. Does not contain consecutive underscores (__)

## Guidelines:
1. Read the selected topic title and content
2. Extract the key theme or subject
3. Create a specific, descriptive ID for this particular post
4. Make it unique and filesystem-friendly

## Output:

### 1. Save the Post ID:
Create file: `posts/current_post_id.txt`

Write ONLY the post ID, nothing else. One line, no explanation.

### 2. Copy Selected Topic to Post-Specific File:
Copy the content from `posts/{research_id}_selected_topic_temp.md` to:
`posts/[YOUR_GENERATED_POST_ID]_selected_topic.md`

**Important:** Replace `[YOUR_GENERATED_POST_ID]` with the actual post ID you just generated in step 1 above.

This creates the permanent, post-specific version of the selected topic.

### 3. Remove Selected Topic from Research File:
Delete the selected topic from `posts/{research_id}_topics.md`

This keeps the research file clean and shows only unused topics for future runs.

**How to remove:**
- Locate the selected topic section in the research file (e.g., "## Topic 5: [Title]")
- Delete the entire section including all its content
- Keep all other topics intact
- The file will now have one fewer topic, making it clear what's been used

### 4. Update Selected Topics Tracking:
**Only after successfully deleting from research file**, update the entry in `posts/selected_topics.md` by adding the post_id:

Find the entry for today's selected topic and update it from:
```markdown
## [Current Date]: [Topic Title]
Research ID: {research_id}
Selected: {current_date}
Status: Pending post creation
```

To:
```markdown
## [Current Date]: [Topic Title]
Research ID: {research_id}
Post ID: [the generated post_id]
Selected: {current_date}
Status: In progress
```

## Example Post IDs:
If the selected topic is about "OpenAI launches new GPT model", the post_id might be:
- openai_gpt_launch_20240924
- new_gpt_model_v1
- ai_breakthrough_sept24

Remember: The post_id should be specific to this exact topic, while research_id was general to the batch.