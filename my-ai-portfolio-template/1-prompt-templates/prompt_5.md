# Prompt 05: Debugging Python Code

**Task:** I wanted the AI to identify and fix errors in my Python code.

## Weak prompt (before)

```text
Fix my Python code.
```

## Improved prompt (after)

```text
ROLE: Act as an experienced Python programming teacher and debugger.

TASK: Find and fix errors in my Python code.

CONTEXT: I am a beginner learning Python for placement examinations. I sometimes get errors while solving programming problems.

INSTRUCTIONS / CONSTRAINTS:
Read the code carefully.
Identify the exact error.
Explain why the error occurs.
Provide the corrected Python code.
Explain the corrected code line by line.
Show the expected output.
Use simple English.
Do not change the original logic unnecessarily.

FORMAT / AUDIENCE / TONE:
Format: Error, reason, corrected code, and output.
Audience: Beginner Python students.
Tone: Friendly and easy to understand.
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 3 | 2 | 3 | 3 |
| ChatGPT | after | 5 | 5 | 5 | 5 |
| Gemini | before | 3 | 3 | 3 | 4 |
| Gemini | after | 5 | 5 | 4 | 5 |
| Claude | before | 4 | 3 | 4 | 4 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 3 | 3 | 3 | 3 |
| Copilot | after | 5 | 4 | 4 | 4 |

## Failure observed

The weak prompt did not explain the programming language, type of error, or expected explanation.

## Change made

- Added a Python debugging role.
- Explained my beginner-level learning context.
- Asked the AI to identify the exact error.
- Requested corrected code and expected output.
- Asked for a line-by-line explanation.

## Result after change

The improved prompt provided a clearer debugging explanation, corrected code, and expected output.

## Honest conclusion

Giving clear debugging instructions helps AI identify errors and explain how to fix them.

