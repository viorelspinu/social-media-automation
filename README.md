# Social Media Automation

Automated social media content generation system for creating engaging posts with AI-generated content and images.

## Features

- **Multi-brand Support**: Supports different content strategies (empowerment, tech_romanian)
- **Research-driven Content**: Automated topic research and selection
- **Hook Generation**: Creates engaging hooks for social media posts
- **Image Generation**: Automated image creation using Replicate AI
- **Quality Review**: Built-in quality control and anti-AI detection verification
- **Brand Guidelines**: Adherence to brand voice and style

## Structure

```
automation/
├── src/
│   └── create_post.py          # Main post creation script
├── prompts/
│   ├── empowerment/            # Empowerment content prompts
│   └── tech_romanian/          # Romanian tech content prompts
├── logs/                       # Execution logs and prompt history
├── create_post.sh              # Main execution script
├── cleanup_post.sh             # Cleanup utility
└── generate_image.sh           # Image generation script
```

## Requirements

- Python 3.x
- Anthropic API key (for Claude)
- Replicate API key (for image generation)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/social-media-automation.git
cd social-media-automation
```

2. Set up environment variables:
```bash
export ANTHROPIC_API_KEY="your-api-key"
export REPLICATE_API_TOKEN="your-replicate-token"
```

3. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

## Usage

Generate a post using the default prompt set:
```bash
./automation/create_post.sh
```

Generate a post using a specific prompt set:
```bash
./automation/create_post.sh empowerment
# or
./automation/create_post.sh tech_romanian
```

## Workflow

1. **Generate Research ID**: Creates unique identifier for content session
2. **Research Topics**: Finds trending and relevant topics
3. **Select Best Topic**: Evaluates and selects the most engaging topic
4. **Generate Post ID**: Creates unique identifier for the post
5. **Load Brand Guidelines**: Applies brand voice and style rules
6. **Create Hooks**: Generates multiple hook options
7. **Select Best Hook**: Chooses the most engaging hook
8. **Create Facebook Post**: Generates final post content
9. **Generate Image**: Creates accompanying visual content
10. **Quality Review**: Validates content quality and engagement potential
11. **Anti-AI Verification**: Ensures content doesn't appear AI-generated

## Configuration

Brand guidelines and prompt configurations are stored in the `prompts/` directory. Each prompt set includes:

- Research topic guidelines
- Topic selection criteria
- Hook creation templates
- Post format specifications
- Image generation prompts
- Quality review standards

## Output

Generated content is stored in the parent directory's `posts/` folder, organized by prompt set:
- Selected topics
- Hooks
- Final Facebook posts
- Generated images
- Quality review reports

## License

MIT

## Contributing

Contributions welcome! Please open an issue or submit a pull request.
