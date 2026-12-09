# textkit: demo for Issue Fixer Agent

A tiny Python text library with **3 planted bugs**, used to demo [Issue Fixer Agent](https://github.com/angeliancoronaalejandre-bit/issue-fixer-agent): label a bug report `ai-fix`, and the agent finds the cause, comments with a fix plan, and opens a pull request with the fix.

## Try it

1. Open an issue using one of the bug reports below.
2. Add the label `ai-fix`.
3. Watch the **Actions** tab: in about a minute the agent comments on the issue and opens a pull request.

## Bug reports to file

**1. `average_word_length` crashes on empty text**
> `textkit.average_word_length("")` raises `ZeroDivisionError: division by zero`. Empty text should return `0.0` instead of crashing.

**2. `format_duration(3600)` says "60 minutes" instead of "1 hour"**
> `format_duration(7200)` correctly returns "2 hours", but exactly one hour, `format_duration(3600)`, returns "60 minutes". It should return "1 hour".

**3. `truncate` returns text longer than `max_length`**
> `truncate("hello world", 8)` returns `"hello wo..."`, which is 11 characters long. The result should never be longer than `max_length`, including the `"..."`. Expected: `"hello..."`.

## Run the tests

```bash
pip install pytest
python -m pytest
```
