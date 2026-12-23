# Paste this into Claude Code (run from inside this folder)

Read CLAUDE.md and everything in docs/ first. Then get this calculator live on my Showit site in a way that lets you update it later without me pasting code.

Do these in order, and stop where it says stop:

1. Run `python3 build.py`, then `python3 tests/test.py`. Install what's missing. Fix anything that fails before moving on.
2. Ask me these questions in one message, then STOP and wait:
   - What is my agency's name?
   - Which phone number should be public? (Now: 267-234-4130)
   - Out of 10 Local Services leads, how many want the big job? Out of 10 Search leads?
   - Are the plan prices still $250, $600 and $1,000?
3. Build the "job mix" described in CLAUDE.md, using my answers. Add tests for it.
4. Show me before-and-after results for Arizona: water heater, sewer line, AC replacement and furnace, on each plan. STOP until I say the numbers look right.
5. Ask before creating anything on GitHub. Once I say yes, create a public repo named `lead-calculator`, push it, and turn on GitHub Pages with GitHub Actions as the source.
6. Check that the live calculator.js loads. Then give me the exact two-line Showit snippet with the real address filled in, plus the steps in docs/showit-steps.md.
7. I'll paste the snippet into Showit and send you the preview link. Check it at desktop, 1024px and phone width if you can open it. If you can't, tell me what to look for.

Rules:
- Explain things in plain English. I'm a marketer, not a developer.
- Never make up statistics, reviews or client results.
- Never publish my Showit site. I do that.
