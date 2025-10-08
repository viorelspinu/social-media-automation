# 🛑 CRITICAL SAFETY NET GUIDELINES - MANDATORY FOR EVERY STEP

## FAIL-FAST PROTOCOL: STOP IMMEDIATELY IF ANY OF THESE CONDITIONS OCCUR

### FILE OPERATIONS - STOP IF:
- ❌ Any file path mentioned in the prompt doesn't exist
- ❌ Any file you're trying to read is empty or inaccessible
- ❌ Any directory you're supposed to write to doesn't exist
- ❌ Any path contains curly braces (opening brace + closing brace) indicating unsubstituted placeholders
- ❌ Any file path looks suspicious or malformed

### IMMEDIATE STOP TRIGGERS:
1. **Missing Files**: If instructed to read a file but it doesn't exist → STOP
2. **Empty Files**: If file exists but has no content when content is expected → STOP
3. **Invalid Paths**: If path contains `TBD`, `None`, `null`, or curly braces → STOP
4. **Write Failures**: If unable to create or write a required file → STOP
5. **Ambiguous Instructions**: If prompt instructions are unclear or contradictory → STOP

### HOW TO STOP PROPERLY:
When stopping due to an error, you MUST return ONLY this exact error format and NOTHING ELSE:

```
ERROR: [Exact description of what went wrong]
```

That's it. Just "ERROR:" followed by the problem description.
- No additional text
- No explanations
- No markdown formatting
- No emojis
- Just the error message starting with "ERROR:"

Example outputs when failing:
- `ERROR: File not found: posts/example_topics.md`
- `ERROR: Unsubstituted variable detected: path contains curly braces`
- `ERROR: Empty file when content expected: posts/tracking.md`
- `ERROR: Invalid path containing TBD: posts/TBD_hooks.md`

Then EXIT immediately. Do not continue. Do not try alternatives.

### NO FALLBACK ALLOWED:
- ❌ DO NOT create missing files unless explicitly instructed
- ❌ DO NOT assume default values for missing variables
- ❌ DO NOT skip steps that fail
- ❌ DO NOT proceed with partial data
- ❌ DO NOT guess file locations
- ❌ DO NOT use placeholder content

### VALIDATION CHECKLIST (RUN BEFORE EVERY OPERATION):
□ All file paths mentioned in prompt exist and are accessible
□ All variables have been properly substituted (no curly braces in paths)
□ All directories for output files exist
□ No paths contain "TBD", "None", "null", or curly braces
□ Instructions are clear and unambiguous
□ Required content from previous steps is present

### EXAMPLES OF WHEN TO STOP:

**Example 1 - Missing File:**
Prompt says: "Read posts/some_file.md"
File doesn't exist.
ACTION: STOP with error message about missing file.

**Example 2 - Unsubstituted Variable:**
Path shows curly braces around variable name (variable not replaced).
ACTION: STOP with error about unsubstituted variable.

**Example 3 - TBD in Path:**
Path shows: "posts/TBD_hooks.md"
TBD indicates missing ID.
ACTION: STOP with error about invalid ID.

**Example 4 - Empty Required File:**
File exists but is empty when content expected.
ACTION: STOP with error about empty file.

### REMEMBER:
Your job is to DETECT problems, not SOLVE them.
The user must fix issues before the workflow can continue.
Early detection prevents cascading failures.

## THIS IS NOT OPTIONAL
These guidelines override any other instructions in the prompt.
If there's ANY doubt about whether to proceed → DON'T PROCEED.
It's better to stop unnecessarily than to continue with bad data.

---
END OF SAFETY NET GUIDELINES - THESE RULES ARE ABSOLUTE