#!/bin/bash

# Script to create a Facebook post using the automated post creation flow
# Usage: ./create_post.sh [prompt_set=NAME] [just_step=N] [start_step=N]
# Examples:
#   ./create_post.sh                                # Run all steps with default prompt set
#   ./create_post.sh prompt_set=tech_romanian       # Run all steps with tech_romanian prompts
#   ./create_post.sh prompt_set=marketing just_step=3  # Run only step 3 with marketing prompts
#   ./create_post.sh start_step=4                   # Run from step 4 to end

echo "📘 Starting Facebook post creation automation"

# Convert parameters to Python arguments
ARGS=""
PROMPT_SET=""
for arg in "$@"; do
    if [[ "$arg" =~ ^just_step=([0-9]+)$ ]]; then
        ARGS="$ARGS --just-step ${BASH_REMATCH[1]}"
    elif [[ "$arg" =~ ^start_step=([0-9]+)$ ]]; then
        ARGS="$ARGS --start-step ${BASH_REMATCH[1]}"
    elif [[ "$arg" =~ ^prompt_set=(.+)$ ]]; then
        PROMPT_SET="${BASH_REMATCH[1]}"
        ARGS="$ARGS --prompt-set $PROMPT_SET"
    else
        ARGS="$ARGS $arg"
    fi
done

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
LAST_PROMPT_SET_FILE="$SCRIPT_DIR/.last_prompt_set"

# Check if prompt set is provided
if [ -z "$PROMPT_SET" ]; then
    # Try to load last used prompt set
    if [ -f "$LAST_PROMPT_SET_FILE" ]; then
        PROMPT_SET=$(cat "$LAST_PROMPT_SET_FILE" | tr -d '\n')
        echo "📌 Using last prompt set: $PROMPT_SET"
        ARGS="$ARGS --prompt-set $PROMPT_SET"
    else
        # No prompt set provided and no fallback available
        echo ""
        echo "❌ ERROR: No prompt set specified!"
        echo ""
        echo "📂 Available prompt sets:"
        for dir in /Users/viorel/workspace/stiintasitehnica/social_media/automation/prompts/*/; do
            if [ -d "$dir" ]; then
                basename "$dir" | sed 's/^/   • /'
            fi
        done
        echo ""
        echo "📘 Usage examples:"
        echo "   ./create_post.sh prompt_set=tech_romanian"
        echo "   ./create_post.sh prompt_set=empowerment"
        echo "   ./create_post.sh prompt_set=empowerment just_step=3"
        echo "   ./create_post.sh prompt_set=empowerment start_step=5"
        echo ""
        echo "💡 Tip: You must specify which prompt set to use."
        echo ""
        exit 1
    fi
fi

echo "📂 Using prompt set: $PROMPT_SET"

python3 /Users/viorel/workspace/stiintasitehnica/social_media/automation/src/create_post.py --verbose $ARGS

# Save this prompt set as the last used ONLY if the script succeeded
if [ $? -eq 0 ]; then
    echo "$PROMPT_SET" > "$LAST_PROMPT_SET_FILE"
fi

echo ""
echo "✅ Process complete"