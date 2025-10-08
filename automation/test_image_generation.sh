#!/bin/bash

# Test script to verify image generation and directory structure
# Usage: ./test_image_generation.sh [prompt_set]

PROMPT_SET="${1:-empowerment}"
BASE_DIR="/Users/viorel/workspace/stiintasitehnica/social_media"
POSTS_DIR="$BASE_DIR/posts/$PROMPT_SET"

echo "🔍 Testing image generation for prompt set: $PROMPT_SET"
echo "================================================"

# Check if prompt set directory exists
if [ ! -d "$POSTS_DIR" ]; then
    echo "❌ ERROR: Prompt set directory doesn't exist: $POSTS_DIR"
    echo "Creating directory..."
    mkdir -p "$POSTS_DIR"
fi

echo ""
echo "📂 Directory structure check:"
echo "-----------------------------"
ls -la "$BASE_DIR/posts/" | grep "^d"

echo ""
echo "🎨 Generating test image..."
echo "----------------------------"
TEST_PROMPT="A simple test image showing a person working with AI technology, warm colors, professional photography style"

# Generate image
"$BASE_DIR/automation/generate_image.sh" "$TEST_PROMPT"

echo ""
echo "📦 Checking generated files in /posts/:"
echo "----------------------------------------"
ls -la "$BASE_DIR/posts/"FINAL_generated_*.png 2>/dev/null || echo "No images in /posts/"

echo ""
echo "🚚 Moving images to prompt set directory..."
echo "--------------------------------------------"
mv "$BASE_DIR/posts/"FINAL_generated_*.png "$POSTS_DIR/" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ Images moved successfully"
else
    echo "⚠️ No images to move or move failed"
fi

echo ""
echo "✅ Final check - Images in $POSTS_DIR:"
echo "----------------------------------------"
ls -la "$POSTS_DIR/"FINAL_generated_*.png 2>/dev/null || echo "No images found"

echo ""
echo "📊 Summary:"
echo "-----------"
IMAGE_COUNT=$(ls "$POSTS_DIR/"FINAL_generated_*.png 2>/dev/null | wc -l | tr -d ' ')
echo "Total images in $POSTS_DIR: $IMAGE_COUNT"

if [ "$IMAGE_COUNT" -gt 0 ]; then
    echo "✅ Image generation and directory structure working correctly!"
else
    echo "❌ No images found - there may be an issue with generation or moving"
fi