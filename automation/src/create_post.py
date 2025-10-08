#!/usr/bin/env python3
"""
Facebook post creation automation script using Claude Code.
Executes each step using the ClaudeCodeRunner class.
"""

import json
import os
import sys
import argparse
from pathlib import Path
import re
from claude_code_runner import ClaudeCodeRunner

class PostCreator:
    def __init__(self, base_dir="/Users/viorel/workspace/stiintasitehnica/social_media", prompt_set=None):
        """Initialize the post creator with paths and configuration."""
        if not prompt_set:
            raise ValueError("No prompt set specified. Use --prompt-set parameter.")

        self.base_dir = Path(base_dir)
        self.automation_dir = self.base_dir / "automation"
        self.logs_dir = self.automation_dir / "logs"
        self.prompts_log_dir = self.logs_dir / "prompts"
        self.prompt_set = prompt_set
        self.prompts_dir = self.automation_dir / "prompts" / prompt_set

        # Set posts directory specific to this prompt set
        self.posts_dir = self.base_dir / "posts" / prompt_set

        # Validate prompt set exists
        if not self.prompts_dir.exists():
            available_sets = [d.name for d in (self.automation_dir / "prompts").iterdir() if d.is_dir()]
            raise ValueError(f"Prompt set '{prompt_set}' not found. Available sets: {', '.join(available_sets)}")

        # Create posts directory for this prompt set if it doesn't exist
        self.posts_dir.mkdir(parents=True, exist_ok=True)
        print(f"📁 Using posts directory: {self.posts_dir}")

        # Create Claude runner instance
        self.claude_runner = ClaudeCodeRunner(verbose=True)

        # Two separate IDs: research_id for research batch, post_id for specific post
        self.research_id = None
        self.post_id = None
        self.session_dir = None  # Initialize as None

        # No content to load - will be researched
        self.post_content = {}


    def setup_directories(self):
        """Create necessary directories for logs and prompts."""
        # Use post_id for session directory (will be set after step 4)
        if self.post_id:
            self.session_dir = self.prompts_log_dir / self.post_id
        elif self.research_id:
            # Use research_id temporarily until post_id is generated
            self.session_dir = self.prompts_log_dir / self.research_id
        else:
            # Fallback to temp directory
            self.session_dir = self.prompts_log_dir / "temp_session"

        self.session_dir.mkdir(parents=True, exist_ok=True)
        print(f"📁 Using log directory: {self.session_dir}")



    def load_prompt_template(self, prompt_file):
        """Load a prompt template file."""
        # Remove leading slash and automation/prompts prefix if present
        prompt_file = prompt_file.lstrip('/')
        if prompt_file.startswith('automation/prompts/'):
            prompt_file = prompt_file.replace('automation/prompts/', '')

        # Build path to the prompt in the current prompt set
        prompt_path = self.prompts_dir / prompt_file

        if not prompt_path.exists():
            raise FileNotFoundError(f"Prompt template not found: {prompt_path}")

        with open(prompt_path, 'r') as f:
            prompt_content = f.read()

        # Replace posts/ references with posts/{prompt_set}/ for proper directory isolation
        prompt_content = prompt_content.replace('`posts/', f'`posts/{self.prompt_set}/')
        prompt_content = prompt_content.replace('Save to: posts/', f'Save to: posts/{self.prompt_set}/')
        prompt_content = prompt_content.replace('saved as: posts/', f'saved as: posts/{self.prompt_set}/')
        prompt_content = prompt_content.replace('File: posts/', f'File: posts/{self.prompt_set}/')

        # Load and append safety guidelines to every prompt
        safety_path = self.prompts_dir / "SAFETY_NET_GUIDELINES.md"
        if safety_path.exists():
            with open(safety_path, 'r') as f:
                safety_guidelines = f.read()
                prompt_content = prompt_content + "\n\n---\n\n" + safety_guidelines

        return prompt_content

    def substitute_variables(self, text, variables):
        """Substitute variables in the text."""
        for key, value in variables.items():
            text = text.replace(f"{{{key}}}", str(value))

        # Check for any remaining unsubstituted variables
        import re
        remaining_vars = re.findall(r'\{[^}]+\}', text)
        if remaining_vars:
            print("\n" + "❌" * 30)
            print("❌ ERROR: Unsubstituted variables found!")
            print(f"❌ Variables still in prompt: {remaining_vars}")
            print("❌ Available variables were: " + str(list(variables.keys())))
            print("❌" * 30 + "\n")
            raise ValueError(f"Unsubstituted variables remain: {remaining_vars}")

        return text


    def run_claude_code(self, prompt_file, step_name, continue_conversation=True):
        """Run Claude Code using the ClaudeCodeRunner directly."""
        if not prompt_file:
            print(f"⏭️  Skipping step (no prompt file): {step_name}")
            return True

        print(f"🤖 Running Claude Code for: {step_name}")

        # Clearly show conversation status
        print("\n\n\n" + "="*60)
        if continue_conversation:
            print("🔗 CONTINUING EXISTING CONVERSATION")
        else:
            print("🆕 STARTING FRESH CONVERSATION")
        print("="*60 + "\n\n\n")

        # Change to the base directory for proper relative paths
        original_dir = os.getcwd()
        os.chdir(self.base_dir)

        try:
            # Execute the prompt file directly using ClaudeCodeRunner
            result = self.claude_runner.execute_prompt_file(
                str(prompt_file),
                continue_conversation=continue_conversation
            )

            success = result["success"]

            # Check if output is suspiciously short (likely an error)
            output_text = "\n".join(result.get("output", []))
            if success and len(output_text) <= 20:
                print("\n" + "❌" * 30)
                print(f"❌ ERROR: AI returned minimal output (only {len(output_text)} chars)")
                print(f"❌ Output was: '{output_text}'")
                print(f"❌ This likely indicates an error condition")
                print("❌" * 30 + "\n")

                # Check if it's an ERROR message from our safety net
                if output_text.startswith("ERROR:"):
                    print(f"❌ AI Error: {output_text}")

                return False

            if success:
                print(f"✅ Step completed: {step_name}")
            else:
                print(f"❌ Step failed: {step_name}")
                if result.get("error"):
                    print(f"   Error: {result['error']}")

            return success

        finally:
            os.chdir(original_dir)

    def execute_step(self, step_name, prompt_template, variables, continue_conversation=True):
        """Execute a single step."""
        print(f"\n\n{'='*60}")
        print(f"📍 {step_name}")
        print("-" * 60)

        # Load the prompt template
        template = self.load_prompt_template(prompt_template)

        # Substitute variables
        prompt = self.substitute_variables(template, variables)

        # Ensure we have a session directory for logging
        if not self.session_dir:
            # Create a temporary session dir if needed
            temp_id = self.post_id if self.post_id else "temp_session"
            self.session_dir = self.prompts_log_dir / temp_id
            self.session_dir.mkdir(parents=True, exist_ok=True)

        # Save to session directory - sanitize filename
        import re
        prompt_filename = step_name.lower()
        prompt_filename = re.sub(r'[^\w\s-]', '', prompt_filename)  # Remove special chars
        prompt_filename = prompt_filename.replace(' ', '_')
        prompt_filename = f"{prompt_filename}.md"
        prompt_path = self.session_dir / prompt_filename

        with open(prompt_path, 'w') as f:
            f.write(prompt)

        print(f"\n📥 PROMPT: {prompt_template}")
        print(f"📝 VARIABLES: post_id={variables.get('post_id', 'TBD')}")
        print(f"✍️  SAVED TO: {prompt_path}")
        print("-" * 60)

        # Run Claude Code
        success = self.run_claude_code(prompt_path, step_name, continue_conversation)

        return success

    def load_research_id(self, validate_topics=True):
        """Load the research ID from the file if it exists.

        Args:
            validate_topics: If True, verify topics file exists. Set to False when loading after Step 1.
        """
        research_id_file = self.posts_dir / "current_research_id.txt"
        if research_id_file.exists():
            with open(research_id_file, 'r') as f:
                self.research_id = f.read().strip()

                # Only validate topics file if requested (not right after Step 1)
                if validate_topics:
                    topics_file = self.posts_dir / f"{self.research_id}_topics.md"
                    if topics_file.exists():
                        print(f"📝 Loaded existing Research ID: {self.research_id}")
                        return True
                    else:
                        print(f"⚠️  Research ID found but topics file missing. Deleting stale ID file.")
                        # Delete the stale research_id file so we can start fresh
                        research_id_file.unlink()
                        self.research_id = None
                        return False
                else:
                    # Just loaded after Step 1, don't validate topics yet
                    print(f"📝 Loaded existing Research ID: {self.research_id}")
                    return True
        return False

    def load_post_id(self):
        """Load the post ID from the file created in step 4."""
        post_id_file = self.posts_dir / "current_post_id.txt"
        if post_id_file.exists():
            with open(post_id_file, 'r') as f:
                self.post_id = f.read().strip()
                print(f"📝 Loaded Post ID: {self.post_id}")
                # Now setup directories with the actual post ID
                self.setup_directories()
                return True
        else:
            print("⚠️ Post ID not found. Will be created in Step 4.")
            return False

    def execute_flow(self, verbose=True, just_step=None, start_step=None):
        """Execute the Facebook post creation flow.

        Args:
            verbose: Enable verbose output
            just_step: Execute only this specific step
            start_step: Execute from this step to the end
        """
        self.verbose = verbose

        # Validate parameters
        if just_step and start_step:
            print("❌ Error: Cannot use both just_step and start_step at the same time")
            return False

        # Check if we have existing research
        has_existing_research = self.load_research_id()

        # For steps that need IDs, load and validate them
        if just_step or start_step:
            # Determine which step we're starting from
            first_step = just_step if just_step else start_step

            # Steps 3+ need research_id
            if first_step >= 3:
                if not self.research_id:
                    self.load_research_id()
                    if not self.research_id:
                        print("\n" + "❌" * 30)
                        print("❌ Error: No research ID found!")
                        print("❌ You must run Steps 1-2 first to create research.")
                        print("❌" * 30 + "\n")
                        return False

            # Steps 5+ need post_id
            if first_step >= 5:
                if not self.post_id:
                    self.load_post_id()
                    if not self.post_id:
                        print("\n" + "❌" * 30)
                        print("❌ Error: No post ID found!")
                        print("❌ You must run Steps 1-4 first to create a post ID.")
                        print("❌" * 30 + "\n")
                        return False

        # Display execution mode
        if just_step:
            print(f"\n🎯 Executing ONLY Step {just_step}")
            if self.research_id:
                print(f"🔬 Using Research ID: {self.research_id}")
            if self.post_id:
                print(f"📝 Using Post ID: {self.post_id}")
        elif start_step:
            print(f"\n🚀 Starting from Step {start_step} to end")
            if self.research_id:
                print(f"🔬 Using Research ID: {self.research_id}")
            if self.post_id:
                print(f"📝 Using Post ID: {self.post_id}")
        else:
            print(f"\n🚀 Starting Facebook post creation (all steps)")
            print(f"📂 Using prompt set: {self.prompt_set}")
            if has_existing_research:
                print(f"🔬 Found existing research: {self.research_id}")
                print("📌 Skipping Steps 1-2 (research already done)")
        print("=" * 60)

        # Prepare variables for substitution
        from datetime import datetime
        now = datetime.now()
        current_date = now.strftime("%Y-%m-%d")
        current_year = now.strftime("%Y")
        current_month = now.strftime("%B")  # Full month name
        current_month_year = now.strftime("%B %Y")  # "January 2025"

        variables = {
            'research_id': self.research_id if self.research_id else 'TBD',
            'post_id': self.post_id if self.post_id else 'TBD',
            'current_date': current_date,
            'current_year': current_year,
            'current_month': current_month,
            'current_month_year': current_month_year
        }

        # Helper function to determine if a step should run
        def should_run_step(step_num):
            # Skip Steps 1-2 if we already have research
            if has_existing_research and not just_step:
                if step_num in [1, 2]:
                    return False

            if just_step:
                return just_step == step_num
            if start_step:
                return step_num >= start_step
            return True  # Run all steps by default

        # Step 1: Generate Research ID
        if should_run_step(1):
            if not self.execute_step(
                "Step 1: Generate Research ID",
                "01_generate_research_id.md",
                variables,
                continue_conversation=False
            ):
                print(f"\n❌ Flow stopped at step 1")
                return False
            # Reload research ID after generation (don't validate topics yet - they don't exist)
            self.load_research_id(validate_topics=False)
            variables['research_id'] = self.research_id
            # Setup initial directories with research_id
            self.setup_directories()

        # Step 2: Research Topics
        if should_run_step(2):
            if not self.execute_step(
                "Step 2: Research Topics",
                "02_research_topics.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 2")
                return False

        # Step 3: Select Best Topic
        if should_run_step(3):
            # Logic: Start fresh when script auto-manages flow (no params)
            # Continue conversation only when user manually controls steps
            should_continue = bool(just_step or start_step)
            if not self.execute_step(
                "Step 3: Select Best Topic",
                "03_select_best_topic.md",
                variables,
                continue_conversation=should_continue
            ):
                print(f"\n❌ Flow stopped at step 3")
                return False

        # Step 4: Generate Post ID
        if should_run_step(4):
            if not self.execute_step(
                "Step 4: Generate Post ID",
                "04_generate_post_id.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 4")
                return False
            # Load the post ID that was created
            self.load_post_id()
            variables['post_id'] = self.post_id
            # Update session directory to use post_id now that we have it
            self.setup_directories()

        # Step 5: Load Brand Guidelines
        if should_run_step(5):
            if not self.execute_step(
                "Step 5: Load Brand Guidelines",
                "05_load_brand_guidelines.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 5")
                return False

        # Step 6: Create Hooks
        if should_run_step(6):
            if not self.execute_step(
                "Step 6: Create Hooks",
                "06_create_hooks.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 6")
                return False

        # Step 7: Select Best Hook
        if should_run_step(7):
            if not self.execute_step(
                "Step 7: Select Best Hook",
                "07_select_best_hook.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 7")
                return False

        # Step 8: Create Facebook Post
        if should_run_step(8):
            if not self.execute_step(
                "Step 8: Create Facebook Post",
                "08_create_facebook_post.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 8")
                return False

        # Step 9: Generate Image
        if should_run_step(9):
            if not self.execute_step(
                "Step 9: Generate Image",
                "09_generate_image.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 9")
                return False

        # Step 10: Quality Review
        if should_run_step(10):
            if not self.execute_step(
                "Step 10: Quality Review",
                "10_quality_review.md",
                variables,
                continue_conversation=True
            ):
                print(f"\n❌ Flow stopped at step 10")
                return False

        # Step 11: Anti-Fuckup Verification (runs 3 times)
        if should_run_step(11):
            print(f"\n\n{'='*60}")
            print(f"🛡️  ANTI-FUCKUP VERIFICATION - 3 PASSES")
            print(f"{'='*60}\n")

            for iteration in range(1, 4):
                print(f"\n🔍 Anti-Fuckup Pass {iteration}/3")
                print("-" * 60)

                if not self.execute_step(
                    f"Step 11: Anti-Fuckup Verification (Pass {iteration}/3)",
                    "11_anti_fuckup_verification.md",
                    variables,
                    continue_conversation=True
                ):
                    print(f"\n❌ Flow stopped at step 11 (pass {iteration})")
                    return False

            print(f"\n✅ Anti-Fuckup Verification Complete - 3 passes done")

        print(f"\n🎉 Facebook post created successfully!")
        print(f"🔬 Research ID: {self.research_id}")
        print(f"📝 Post ID: {self.post_id}")
        print(f"📂 Prompt set used: {self.prompt_set}")
        print(f"📁 Logs saved in: {self.session_dir}")
        return True

    def cleanup(self):
        """Clean up temporary files if needed."""
        # Currently we keep all logs for debugging
        pass


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Create Facebook posts using automated Claude Code flow"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output"
    )
    parser.add_argument(
        "--just-step",
        type=int,
        metavar="N",
        help="Execute only step N (1-11)"
    )
    parser.add_argument(
        "--start-step",
        type=int,
        metavar="N",
        help="Execute from step N to the end (1-11)"
    )
    parser.add_argument(
        "--prompt-set",
        type=str,
        default=None,
        help="Name of the prompt set directory to use (required)"
    )

    args = parser.parse_args()

    try:
        # Check if prompt_set is provided
        if not args.prompt_set:
            print("\n❌ ERROR: No prompt set specified!")
            print("\n📂 Available prompt sets:")
            from pathlib import Path
            prompts_dir = Path("/Users/viorel/workspace/stiintasitehnica/social_media/automation/prompts")
            for prompt_set_dir in prompts_dir.iterdir():
                if prompt_set_dir.is_dir():
                    print(f"   • {prompt_set_dir.name}")

            print("\n📘 Usage examples:")
            print("   ./create_post.sh prompt_set=tech_romanian")
            print("   ./create_post.sh prompt_set=empowerment")
            print("   ./create_post.sh prompt_set=empowerment just_step=3")
            print("\n💡 Tip: You must specify a prompt set to run the automation.\n")
            sys.exit(1)

        # Create and run the post creator
        creator = PostCreator(prompt_set=args.prompt_set)
        success = creator.execute_flow(
            verbose=args.verbose,
            just_step=args.just_step,
            start_step=args.start_step
        )

        # Clean up
        creator.cleanup()

        # Exit with appropriate code
        sys.exit(0 if success else 1)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()