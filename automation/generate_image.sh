#!/bin/bash

# Script to generate images using Replicate API with Flux 1.1 Pro model
# Usage: ./generate_image.sh "prompt for the image"

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if prompt is provided
if [ $# -eq 0 ]; then
    echo -e "${RED}Error: No prompt provided${NC}"
    echo "Usage: $0 \"your image prompt\""
    echo "Example: $0 \"a cute cat eating pasta\""
    exit 1
fi

# Load environment variables from .env file
# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
ENV_FILE="$SCRIPT_DIR/.env"
if [ -f "$ENV_FILE" ]; then
    export $(cat "$ENV_FILE" | grep -v '^#' | xargs)
else
    echo -e "${RED}Error: .env file not found at $ENV_FILE${NC}"
    exit 1
fi

# Check if REPLICATE_API_TOKEN is set
if [ -z "$REPLICATE_API_TOKEN" ]; then
    echo -e "${RED}Error: REPLICATE_API_TOKEN not found in .env file${NC}"
    exit 1
fi

PROMPT="$1"
# Get the parent directory of the script location
OUTPUT_DIR="$(dirname "$SCRIPT_DIR")/posts"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
OUTPUT_FILENAME="FINAL_generated_${TIMESTAMP}.png"
OUTPUT_PATH="${OUTPUT_DIR}/${OUTPUT_FILENAME}"

echo -e "${YELLOW}🎨 Starting image generation...${NC}"
echo "Prompt: $PROMPT"
echo "Model: black-forest-labs/flux-1.1-pro"

# Create prediction using Replicate API
echo -e "${YELLOW}📤 Sending request to Replicate...${NC}"
RESPONSE=$(curl -s -X POST \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "input": {
      "prompt": "'"$PROMPT"'",
      "aspect_ratio": "1:1",
      "output_format": "png",
      "output_quality": 100
    }
  }' \
  https://api.replicate.com/v1/models/black-forest-labs/flux-1.1-pro/predictions)

# Extract prediction ID from response
PREDICTION_ID=$(echo "$RESPONSE" | grep -o '"id":"[^"]*' | cut -d'"' -f4)

if [ -z "$PREDICTION_ID" ]; then
    echo -e "${RED}Error: Failed to create prediction${NC}"
    echo "Response: $RESPONSE"
    exit 1
fi

echo "Prediction ID: $PREDICTION_ID"

# Poll for completion
echo -e "${YELLOW}⏳ Waiting for image generation (this may take 30-60 seconds)...${NC}"

MAX_ATTEMPTS=60
ATTEMPT=0

while [ $ATTEMPT -lt $MAX_ATTEMPTS ]; do
    ATTEMPT=$((ATTEMPT + 1))

    # Get prediction status
    STATUS_RESPONSE=$(curl -s -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
        "https://api.replicate.com/v1/predictions/$PREDICTION_ID")

    STATUS=$(echo "$STATUS_RESPONSE" | grep -o '"status":"[^"]*' | cut -d'"' -f4)

    if [ "$STATUS" = "succeeded" ]; then
        echo -e "${GREEN}✅ Image generation complete!${NC}"

        # Extract image URL
        IMAGE_URL=$(echo "$STATUS_RESPONSE" | grep -o '"output":"[^"]*' | cut -d'"' -f4)

        if [ -z "$IMAGE_URL" ]; then
            echo -e "${RED}Error: No output URL found${NC}"
            echo "Response: $STATUS_RESPONSE"
            exit 1
        fi

        # Download the image
        echo -e "${YELLOW}📥 Downloading image...${NC}"
        curl -s "$IMAGE_URL" -o "$OUTPUT_PATH"

        if [ $? -eq 0 ]; then
            echo -e "${GREEN}✅ Image saved to: $OUTPUT_PATH${NC}"

            # Show file size
            FILE_SIZE=$(ls -lh "$OUTPUT_PATH" | awk '{print $5}')
            echo "File size: $FILE_SIZE"

            # Show relative path for user
            RELATIVE_PATH="posts/${OUTPUT_FILENAME}"
            echo -e "${GREEN}📸 Relative path: $RELATIVE_PATH${NC}"
        else
            echo -e "${RED}Error: Failed to download image${NC}"
            exit 1
        fi

        break
    elif [ "$STATUS" = "failed" ]; then
        echo -e "${RED}❌ Image generation failed${NC}"
        ERROR=$(echo "$STATUS_RESPONSE" | grep -o '"error":"[^"]*' | cut -d'"' -f4)
        echo "Error: $ERROR"
        exit 1
    elif [ "$STATUS" = "canceled" ]; then
        echo -e "${RED}❌ Image generation was canceled${NC}"
        exit 1
    else
        # Still processing
        if [ $((ATTEMPT % 5)) -eq 0 ]; then
            echo "   Status: $STATUS (attempt $ATTEMPT/$MAX_ATTEMPTS)..."
        fi
        sleep 2
    fi
done

if [ $ATTEMPT -ge $MAX_ATTEMPTS ]; then
    echo -e "${RED}❌ Timeout: Image generation took too long${NC}"
    exit 1
fi

echo -e "${GREEN}🎉 Done!${NC}"