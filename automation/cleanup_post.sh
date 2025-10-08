#!/bin/bash

# Script to move current post files to old/ directory after posting to Facebook
# Keeps research files intact for future posts
# Now supports prompt-set-specific directories

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Get script directory and set paths
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
BASE_DIR="$(dirname "$SCRIPT_DIR")"
POSTS_BASE_DIR="$BASE_DIR/posts"
LAST_PROMPT_SET_FILE="$SCRIPT_DIR/.last_prompt_set"

# Parse arguments
DRY_RUN=false
PROMPT_SET=""

for arg in "$@"; do
    if [ "$arg" == "--dry-run" ] || [ "$arg" == "-n" ]; then
        DRY_RUN=true
    elif [[ "$arg" =~ ^prompt_set=(.+)$ ]]; then
        PROMPT_SET="${BASH_REMATCH[1]}"
    fi
done

if [ "$DRY_RUN" = true ]; then
    echo -e "${YELLOW}🔍 DRY RUN MODE - No files will be moved${NC}\n"
fi

# Check if prompt set is provided
if [ -z "$PROMPT_SET" ]; then
    # Try to load last used prompt set
    if [ -f "$LAST_PROMPT_SET_FILE" ]; then
        PROMPT_SET=$(cat "$LAST_PROMPT_SET_FILE" | tr -d '\n')
        echo -e "${BLUE}📌 Using last prompt set: ${PROMPT_SET}${NC}"
    else
        echo -e "${RED}❌ Error: No prompt set specified!${NC}\n"
        echo -e "${BLUE}Available prompt sets:${NC}"
        for dir in "$POSTS_BASE_DIR"/*/; do
            if [ -d "$dir" ]; then
                basename "$dir" | sed 's/^/   • /'
            fi
        done
        echo ""
        echo -e "${GREEN}Usage:${NC}"
        echo "   ./cleanup_post.sh prompt_set=tech_romanian"
        echo "   ./cleanup_post.sh prompt_set=empowerment"
        echo "   ./cleanup_post.sh prompt_set=empowerment --dry-run"
        echo ""
        exit 1
    fi
fi

# Set prompt-set-specific directory
POSTS_DIR="$POSTS_BASE_DIR/$PROMPT_SET"
OLD_DIR="$POSTS_DIR/old"

# Check if posts directory exists
if [ ! -d "$POSTS_DIR" ]; then
    echo -e "${RED}❌ Error: Posts directory for '$PROMPT_SET' does not exist${NC}"
    echo "   Path: $POSTS_DIR"
    exit 1
fi

echo -e "${BLUE}📂 Using prompt set: ${PROMPT_SET}${NC}"

# Function to print what we're doing
log_action() {
    if [ "$DRY_RUN" = true ]; then
        echo -e "${BLUE}[DRY RUN]${NC} $1"
    else
        echo -e "$1"
    fi
}

# Change to posts directory
cd "$POSTS_DIR" || {
    echo -e "${RED}❌ Error: Cannot access posts directory at $POSTS_DIR${NC}"
    exit 1
}

# Check if current_post_id.txt exists
POST_ID=""
if [ -f "current_post_id.txt" ]; then
    POST_ID=$(cat current_post_id.txt | tr -d '\n')
    echo -e "${GREEN}📦 Cleaning up post: ${POST_ID}${NC}"
else
    echo -e "${YELLOW}⚠️  No current_post_id.txt found${NC}"
    echo -e "${BLUE}Will clean up any remaining post files...${NC}"
fi

echo "=================================================="
echo ""

# Create old directory if it doesn't exist
if [ ! -d "$OLD_DIR" ]; then
    log_action "${GREEN}📁 Creating old/ directory${NC}"
    if [ "$DRY_RUN" = false ]; then
        mkdir -p "$OLD_DIR"
    fi
fi

# Files to keep (research files)
KEEP_FILES=(
    "current_research_id.txt"
    "*_topics.md"
    "selected_topics.md"
)

# Files to move (post-specific files)
MOVE_PATTERNS=(
    "current_post_id.txt"
    "*_selected_topic.md"
    "*_selected_topic_temp.md"
    "*_hooks.md"
    "*_selected_hook.md"
    "*_facebook.md"
    "FINAL_*_facebook.md"
    "*_image.md"
    "FINAL_generated_*.png"
    "*_review.md"
    "brand_guidelines_summary.md"
)

# Count files to be moved
FILES_TO_MOVE=0
for pattern in "${MOVE_PATTERNS[@]}"; do
    for file in $pattern; do
        if [ -f "$file" ]; then
            ((FILES_TO_MOVE++))
        fi
    done
done

if [ $FILES_TO_MOVE -eq 0 ]; then
    echo -e "${YELLOW}📭 No post files found to clean up${NC}"
    echo -e "${BLUE}Research files remain intact for next post${NC}"
    exit 0
fi

echo -e "${BLUE}Found $FILES_TO_MOVE file(s) to move${NC}\n"

# Move post files to old/
echo -e "${YELLOW}📋 Moving post files to old/:${NC}"
for pattern in "${MOVE_PATTERNS[@]}"; do
    for file in $pattern; do
        if [ -f "$file" ]; then
            log_action "   • Moving: $file"
            if [ "$DRY_RUN" = false ]; then
                mv "$file" "$OLD_DIR/"
            fi
        fi
    done
done

echo ""
echo -e "${GREEN}✅ Cleanup complete!${NC}"
echo ""

# Show what remains (research files)
echo -e "${BLUE}📚 Research files kept for future posts:${NC}"
for pattern in "${KEEP_FILES[@]}"; do
    for file in $pattern; do
        if [ -f "$file" ]; then
            echo "   • $file"
        fi
    done
done

echo ""
echo "=================================================="
echo ""

if [ "$DRY_RUN" = true ]; then
    echo -e "${YELLOW}This was a dry run. To actually move files, run without --dry-run${NC}"
else
    echo -e "${GREEN}✨ Ready for next post! Use the same research or start fresh.${NC}"
fi

echo -e "${BLUE}Prompt set: ${PROMPT_SET}${NC}"