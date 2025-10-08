import pty
import subprocess
import select
import sys
import os
import re
import json


# ANSI color codes
class Colors:
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"  # Gray color for tool output
    BOLD = "\033[1m"
    DIM = "\033[2m"   # Dim text (appears smaller/fainter)
    END = "\033[0m"


class SmartOutput:
    def __init__(self, verbose=True):
        self.content_buffer = ""
        self.verbose = verbose
        self.output_lines = []  # Store all output for non-verbose mode

    def process_json_stream(self, json_line):
        """Process a single JSON line from Claude's stream-json output"""
        try:
            data = json.loads(json_line)
            event_type = data.get("type")

            # Handle different event types based on actual stream-json output
            if event_type == "system":
                # System initialization
                if self.verbose and data.get("subtype") == "init":
                    print(f"{Colors.CYAN}🚀 Claude session started{Colors.END}", flush=True)

            elif event_type == "assistant":
                # Claude's text response
                message = data.get("message", {})
                content_blocks = message.get("content", [])

                for block in content_blocks:
                    if block.get("type") == "text":
                        text = block.get("text", "")
                        if text and self.verbose:
                            print(f"{Colors.WHITE}📝 {text}{Colors.END}", flush=True)
                            self.output_lines.append(text)

                    elif block.get("type") == "tool_use":
                        tool_name = block.get("name", "unknown")
                        tool_input = block.get("input", {})
                        if self.verbose:
                            print(f"\n{Colors.YELLOW}{'─'*60}{Colors.END}", flush=True)
                            print(f"{Colors.YELLOW}🔧 Calling Tool: {Colors.BOLD}{tool_name}{Colors.END}", flush=True)

                            # Special handling for TodoWrite to show full formatted output
                            if tool_name == "TodoWrite" and tool_input.get("todos"):
                                print(f"{Colors.CYAN}📋 Todo List Update:{Colors.END}", flush=True)
                                todos = tool_input.get("todos", [])
                                for i, todo in enumerate(todos, 1):
                                    status = todo.get("status", "unknown")
                                    content = todo.get("content", "")

                                    # Status emoji
                                    if status == "completed":
                                        status_icon = "✅"
                                        status_color = Colors.GREEN
                                    elif status == "in_progress":
                                        status_icon = "🔄"
                                        status_color = Colors.YELLOW
                                    elif status == "pending":
                                        status_icon = "⏳"
                                        status_color = Colors.GRAY
                                    else:
                                        status_icon = "❓"
                                        status_color = Colors.RED

                                    print(f"{Colors.CYAN}   {i}. {status_color}{status_icon} [{status}]{Colors.END} {content}", flush=True)

                            # Regular parameter display for other tools
                            elif tool_input:
                                print(f"{Colors.CYAN}📋 Parameters:{Colors.END}", flush=True)
                                for key, value in tool_input.items():
                                    # Format value for display - much more compact
                                    if isinstance(value, str):
                                        value_display = str(value)
                                        # For very long strings, just show first 100 chars
                                        if len(value_display) > 100:
                                            value_display = value_display[:100] + "..."
                                        # Replace newlines with spaces for compact display
                                        value_display = ' '.join(value_display.split())
                                    elif isinstance(value, (list, dict)):
                                        value_display = json.dumps(value)
                                        if len(value_display) > 100:
                                            value_display = value_display[:100] + "..."
                                    else:
                                        value_display = str(value)

                                    print(f"{Colors.CYAN}   • {key}: {value_display}{Colors.END}", flush=True)
                            print(f"{Colors.YELLOW}{'─'*60}{Colors.END}", flush=True)

            elif event_type == "user":
                # Tool results coming back
                message = data.get("message", {})
                content = message.get("content", [])

                for item in content:
                    if item.get("type") == "tool_result":
                        tool_content = item.get("content", "")
                        if tool_content and self.verbose:
                            content_str = str(tool_content)

                            # Limit tool output to 250 characters
                            MAX_TOOL_OUTPUT = 250

                            if len(content_str) > MAX_TOOL_OUTPUT:
                                # Take first 200 chars and add ellipsis info
                                result_display = content_str[:200].rstrip() + f"... ({len(content_str)-200} more chars)"
                            else:
                                result_display = content_str

                            # Replace newlines with spaces for compact display
                            result_display = ' '.join(result_display.split())

                            # Display tool result - use normal gray (not dim) for readability
                            print(f"{Colors.GREEN}✅ Tool Result: {Colors.GRAY}{result_display}{Colors.END}", flush=True)
                            print(f"{Colors.GRAY}{'─'*60}{Colors.END}\n", flush=True)

            elif event_type == "result":
                # Final result
                if self.verbose:
                    result_text = data.get("result", "")
                    if result_text:
                        print(f"\n{Colors.GREEN}✨ Complete!{Colors.END}", flush=True)

        except json.JSONDecodeError as e:
            if self.verbose:
                print(f"{Colors.RED}⚠️ JSON parse error: {e}{Colors.END}", flush=True)
        except Exception as e:
            if self.verbose:
                print(f"{Colors.RED}⚠️ Error processing stream: {e}{Colors.END}", flush=True)

    def process_output(self, raw_data):
        """Process raw JSON stream output from Claude"""
        self.content_buffer += raw_data

        # Process complete JSON lines
        while "\n" in self.content_buffer:
            line, self.content_buffer = self.content_buffer.split("\n", 1)
            line = line.strip()

            if line:  # Skip empty lines
                self.process_json_stream(line)


class ClaudeCodeRunner:
    def __init__(self, verbose=True, mcp_config=None):
        self.verbose = verbose
        self.mcp_config = mcp_config

    def execute_prompt_file(self, prompt_file, continue_conversation=False):
        """Execute a prompt from a file and return the result"""
        if self.verbose:
            print(f"{Colors.BLUE}{Colors.BOLD}🚀 Running Claude with smart output...{Colors.END}")
            # Print current working directory
            import os
            cwd = os.getcwd()
            print(f"{Colors.YELLOW}{Colors.BOLD}📍 Working Directory: {cwd}{Colors.END}")
            print(f"{Colors.YELLOW}{'=' * 60}{Colors.END}")

        # Read prompt from file
        try:
            with open(prompt_file, "r") as f:
                prompt = f.read().strip()
            if self.verbose:
                print(f"{Colors.CYAN}📋 Using prompt file: {prompt_file}{Colors.END}")
        except FileNotFoundError:
            error_msg = f"Error: Prompt file '{prompt_file}' not found!"
            if self.verbose:
                print(f"{Colors.RED}❌ {error_msg}{Colors.END}")
            return {"success": False, "error": error_msg, "output": []}
        except Exception as e:
            error_msg = f"Error reading prompt file: {e}"
            if self.verbose:
                print(f"{Colors.RED}❌ {error_msg}{Colors.END}")
            return {"success": False, "error": error_msg, "output": []}

        return self.execute_prompt(prompt, continue_conversation=continue_conversation)

    def execute_prompt(self, prompt, continue_conversation=False):
        """Execute a prompt string and return the result"""
        if self.verbose:
            print(f"{Colors.CYAN}{Colors.BOLD}📤 Processing...{Colors.END}\n")

        try:
            # Create smart output processor
            smart_output = SmartOutput(verbose=self.verbose)

            # Create a pseudo-terminal
            master, slave = pty.openpty()

            # Build Claude command with optional MCP config
            cmd = [
                "claude",
            ]

            # Add continue flag if needed
            if continue_conversation:
                cmd.append("--continue")

            cmd.extend([
                "--dangerously-skip-permissions",
                "-p",
                prompt,
                "--output-format",
                "stream-json",
                "--verbose",
            ])

            # Add MCP config if provided
            if self.mcp_config:
                cmd.extend(["--mcp-config", self.mcp_config])
                if self.verbose:
                    print(f"{Colors.CYAN}🔧 Using MCP config: {self.mcp_config}{Colors.END}")

            # Start Claude process with stream-json output
            process = subprocess.Popen(
                cmd,
                stdin=slave,
                stdout=slave,
                stderr=slave,
                start_new_session=True,
            )

            # Close the slave fd in parent process
            os.close(slave)

            # Read from master and process smartly
            try:
                while True:
                    # Check if process is still running
                    if process.poll() is not None:
                        break

                    # Use select to check if there's data to read
                    ready, _, _ = select.select([master], [], [], 1.0)

                    if ready:
                        try:
                            data = os.read(master, 1024).decode(
                                "utf-8", errors="ignore"
                            )
                            if data:
                                # Process this chunk of data intelligently
                                smart_output.process_output(data)
                        except OSError:
                            break

            except KeyboardInterrupt:
                if self.verbose:
                    print(f"\n{Colors.YELLOW}⚠️  Interrupted by user{Colors.END}")
                process.terminate()
                return {
                    "success": False,
                    "error": "Interrupted by user",
                    "output": smart_output.output_lines,
                }
            finally:
                os.close(master)
                process.wait()

            exit_code = process.returncode
            success = exit_code == 0

            if self.verbose:
                if success:
                    print(f"\n{Colors.GREEN}✅ Command completed successfully{Colors.END}")
                else:
                    print(f"\n{Colors.RED}❌ Command failed with exit code: {exit_code}{Colors.END}")

            return {
                "success": success,
                "exit_code": exit_code,
                "output": smart_output.output_lines,
                "error": None if success else f"Process exited with code {exit_code}",
            }

        except Exception as e:
            error_msg = f"Error: {e}"
            if self.verbose:
                print(f"{Colors.RED}💥 {error_msg}{Colors.END}")
            return {"success": False, "error": error_msg, "output": []}


if __name__ == "__main__":
    import sys
    import argparse

    parser = argparse.ArgumentParser(description="Run Claude Code with smart output processing")
    parser.add_argument("prompt_file", help="Path to the prompt file")
    parser.add_argument("--mcp-config", help="Path to MCP configuration JSON file")
    parser.add_argument("--quiet", action="store_true", help="Suppress verbose output")
    parser.add_argument("--continue", dest="continue_conversation", action="store_true", help="Continue previous conversation")

    args = parser.parse_args()

    runner = ClaudeCodeRunner(verbose=not args.quiet, mcp_config=args.mcp_config)
    result = runner.execute_prompt_file(args.prompt_file, continue_conversation=args.continue_conversation)

    if not result["success"]:
        sys.exit(1)