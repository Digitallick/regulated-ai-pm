# Checking an LLM judge against people

An LLM judge is a measuring instrument. Check it the way you would check any instrument before trusting its readings.

1. **Write binary criteria.** Pass or fail against one specific failure. Avoid 1 to 5 scales; they drift and are hard to act on.
2. **Label a sample by hand.** Have someone who knows the domain label outputs pass or fail for that failure. Include clear passes, clear fails and borderline cases.
3. **Split the labels.** Use part to refine the judge prompt and hold the rest back for the check.
4. **Measure on the held-out set.** True positive rate (the judge catches real failures) and true negative rate (the judge passes real passes). Report both; a single agreement percentage hides which way it is wrong.
5. **Iterate the prompt, not the labels.** If the judge disagrees with people, improve the criteria or examples in the prompt and re-measure.
6. **Re-check after changes** to the judge prompt, the judge model or the product.
7. **Keep sampling in production.** A small share of judged outputs goes to human review to catch drift.
