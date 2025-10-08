# Generate Image for Facebook Post

## Files to Read:
1. `posts/{post_id}_selected_topic.md` - The topic details
2. `posts/{post_id}_facebook.md` - The created Facebook post

## Task:
Generate **3 NEW images** for the Facebook post using the Flux 1.1 Pro model via Replicate API. ALWAYS generate fresh images even if an images reference file already exists from a previous attempt. Each image should take a different creative approach to visualizing the topic.

## Image Creation Guidelines:

### Analyze the Post Content:
1. Read the Facebook post to understand the main message
2. Identify key visual elements mentioned or implied
3. Consider the emotional tone of the post
4. Note any specific details that should be visualized

### Image Prompt Requirements:

#### THE ONLY REQUIREMENT:

**CREATE AN IMAGE THAT FEELS WRONG**

**AVOID THE AI ART TRAP:**
- NO epic mechanical explosions
- NO crowds looking at grandiose objects
- NO perfect symmetry
- NO dramatic backlighting
- NO "concept art" aesthetic
- NO trying to impress

**INSTEAD, CREATE DISCOMFORT:**
The image should feel:
- WRONG in a way you can't explain
- DISTURBING but not gory
- FAMILIAR yet ALIEN
- BROKEN or GLITCHED
- UNCOMFORTABLE to look at
- Like something that SHOULDN'T exist

**THINK:**
- Mundane objects behaving impossibly
- Everyday scenes with something deeply off
- Textures that shouldn't exist
- Perspectives that hurt to process
- Things that make viewers say "what the fuck?" not "wow"

**THE GOAL**: Make people UNABLE to scroll because their brain needs to process what's wrong with this image.

No text. No logos. No typical AI art.

#### Technical Requirements:
- **1024x1024 resolution** for Facebook
- **No literal representation** of the topic
- **Focus on psychological discomfort** over visual beauty

#### Content Considerations:
- Avoid copyright/trademark issues
- No identifiable real people without permission
- Culturally sensitive and appropriate
- Relevant to the geographic region if applicable
- Professional and brand-appropriate

### Prompt Construction - AVOIDING THE AI ART TRAP:

**THE OBJECTIVE**: Create an image that people CAN'T scroll past because it feels WRONG.

**Start your prompts with:**
"Create an unsettling image that feels fundamentally wrong..."
"Generate something that shouldn't exist..."
"Make an uncomfortable visual that..."

**NEVER use these AI art clichés:**
- "Epic", "grandiose", "majestic"
- "Explosion", "shatter", "burst"
- "Cinematic", "dramatic lighting"
- "Symmetrical", "perfectly balanced"
- "Awe-inspiring", "breathtaking"

**INSTEAD use:**
- "Wrong", "broken", "glitched"
- "Uncomfortable", "unsettling", "off"
- "Mundane but impossible"
- "Familiar yet alien"
- "Shouldn't exist"

**Let the AI find its own way to create discomfort, not impressiveness.**

## Execution:

### Step 1: Analyze and Decide
Based on the post content, decide:
- Main subject to visualize
- Style (photorealistic vs illustration)
- Mood and atmosphere
- Key visual elements

### Step 2: Create 3 Different Prompts
Create 3 DISTINCT prompts, each taking a different approach:
- **Prompt 1**: [First creative interpretation]
- **Prompt 2**: [Completely different angle]
- **Prompt 3**: [Third unique approach]

Each prompt should feel WRONG in a different way. Avoid variations of the same idea.

### Step 3: Generate All 3 Images
**IMPORTANT: Actually execute these commands to generate real images. Do not skip if images were generated before.**

Execute the generation script 3 times and move them to the correct directory:
```bash
# Generate first image
./automation/generate_image.sh "[prompt 1]"

# Generate second image
./automation/generate_image.sh "[prompt 2]"

# Generate third image
./automation/generate_image.sh "[prompt 3]"

# Move all generated images to the correct prompt set directory
mv posts/FINAL_generated_*.png posts/tech_romanian/ 2>/dev/null

# Verify images were moved
ls -la posts/tech_romanian/FINAL_generated_*.png
```

### Step 4: Save Image References
After generation, create a reference file for all images:

Save to: `posts/{post_id}_image.md`

Content:
```markdown
# Images for Post: {post_id}

## Image 1:
### Prompt Used:
[Exact prompt 1]

### File Location:
posts/FINAL_generated_[timestamp1].png

### Visual Description:
[What this image shows]

### Why This Approach:
[Why this interpretation works]

---

## Image 2:
### Prompt Used:
[Exact prompt 2]

### File Location:
posts/FINAL_generated_[timestamp2].png

### Visual Description:
[What this image shows]

### Why This Approach:
[Why this interpretation works]

---

## Image 3:
### Prompt Used:
[Exact prompt 3]

### File Location:
posts/FINAL_generated_[timestamp3].png

### Visual Description:
[What this image shows]

### Why This Approach:
[Why this interpretation works]

---

## Recommendation:
[Which image works best and why]
```

## Quality Checklist:
- [ ] Image relates directly to post content
- [ ] Professional and high quality
- [ ] No copyright/trademark violations
- [ ] Appropriate for all audiences
- [ ] Eye-catching in Facebook feed
- [ ] Works on mobile devices
- [ ] Could support text overlay if needed
- [ ] Matches brand standards

## Important Notes:
- If the first attempt doesn't produce a good image, try adjusting the prompt
- Consider generating 2-3 variations and picking the best
- Save all attempts for future reference
- Remember that simpler prompts often work better than complex ones