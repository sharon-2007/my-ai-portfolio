# AI Coding – Code Generation and Debugging

## 1. Introduction

In this section, I used AI tools to generate Python code, understand programming concepts, identify errors, and fix bugs. I learned how AI can help beginners improve their coding skills.

## 2. Objective

- Generate Python code using AI.
- Identify errors in the generated code.
- Understand why errors occur.
- Fix errors with AI assistance.
- Learn from the corrected code.

## 3. AI Coding Tools Used

- ChatGPT
- Google Gemini
- Claude
- Microsoft Copilot

## 4. Coding Task

**Task:** Find the first non-repeating character in a string and return its index.

### Prompt given to AI

```text
Write a Python program to find the first non-repeating
character in a string. Explain the code step by step
and show the output.
```

## 5. AI-Generated Python Code

```python
class Solution:
    def firstUniqChar(self, s):
        for i in range(len(s)):
            if s.count(s[i]) == 1:
                return i
        return -1
```

## 6. Bug Identified and Fixed

**Bug:** In an earlier coding attempt, I used an incorrect variable name while sorting strings in an anagram program.

Incorrect code:

```python
s1 = sorted(s1)
t1 = sorted(t1)
```

**Reason:** The variables `s1` and `t1` were used before assigning values to them.

**Corrected code:**

```python
class Solution:
    def isAnagram(self, s, t):
        s1 = sorted(s)
        t1 = sorted(t)

        if s1 == t1:
            return True
        else:
            return False
```

## 7. Test Results

| Test Case | Input | Expected Output | Result |
|-----------|-------|-----------------|--------|
| 1 | s = "leetcode" | 0 | Passed |
| 2 | s = "loveleetcode" | 2 | Passed |
| 3 | s = "aabb" | -1 | Passed |

## 8. What I Learned

- How to generate Python code using AI.
- How to identify variable errors.
- How to correct Python code.
- How to test code using different inputs.
- Why understanding the code is important instead of blindly copying AI output.

## 9. Conclusion

AI coding tools help beginners write, understand, and debug programs. However, AI-generated code should always be checked and tested before using it. This activity improved my Python programming and debugging skills.

