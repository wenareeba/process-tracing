# Updating worksheet

Use this to make your reasoning about one part of the mechanism explicit: how confident you were before a piece of evidence, how much that evidence should move you, and where you end up.

Process Tracing judges evidence by how likely you were to observe it, not by the number of observations, and those judgements need not be numbers (Punton and Welle 2015a, p. 2). The evidence is reviewed twice: once assuming the hypothesised sequence holds, once assuming another sequence explains the outcome (2015a, p. 3). This worksheet writes those two judgements down. Use numbers if they help you think and you can defend them; otherwise use words (much more likely, about as likely, much less likely) and keep the same structure.

The arithmetic below is standard probability (Bayes' rule in odds form). The numbers in the example are invented to show the steps. They are course guidance, not figures from any source.

---

## The rule

1. **Prior.** How confident are you that this part of the mechanism happened, before this piece of evidence? Turn it into odds: odds = p / (1 minus p).
2. **Two likelihoods.** How likely is it that you would find this evidence if the part happened? And if it did not happen?
3. **Likelihood ratio.** Divide the first by the second. Above 1 supports the part; below 1 counts against it; close to 1 tells you little.
4. **Posterior.** New odds = prior odds × likelihood ratio. Turn back to a probability: p = odds / (1 + odds).
5. **Next piece.** The posterior becomes the prior for the next piece of evidence. When you move to the next piece, judge its likelihoods knowing what the earlier pieces showed.

## Worksheet

| Step | Part ____ of the mechanism |
|---|---|
| The part, as a hypothesis | |
| The evidence | |
| Prior probability, and why | |
| Prior odds | |
| How likely to find this evidence if the part happened, and why | |
| How likely to find it if the part did not happen, and why | |
| Likelihood ratio | |
| Posterior odds | |
| Posterior probability | |
| What would change your judgement | |

## Worked example (invented numbers)

Part 1 of a mechanism: civil society organisations began coordinated advocacy because of a campaign. The part and evidence A follow the annex's Box 1 (2015b, p. 5); evidence B and all the numbers are invented. Start undecided.

| Step | Evidence A: few examples of coordinated advocacy before the campaign | Evidence B: minutes of the first joint meeting record that the campaign called it |
|---|---|---|
| Prior probability | 0.5 | 0.6 (the posterior after A) |
| Prior odds | 1 | 1.5 |
| Likely if the part happened | 0.9 | 0.3 |
| Likely if it did not | 0.6 | 0.03 |
| Likelihood ratio | 1.5 | 10 |
| Posterior odds | 1.5 | 15 |
| Posterior probability | 0.6 | 0.94 |

Evidence A is very likely if the part happened, but quite likely even if it did not, so it moves you only a little. Evidence B was not certain to exist, but it would be very unlikely unless the part happened, so it moves you a long way.

Had evidence A gone the other way (clear coordinated advocacy before the campaign), the two likelihoods would be 0.1 if the part happened (1 minus 0.9) and 0.4 if it did not (1 minus 0.6). The ratio is 0.25, and confidence falls from 0.5 to 0.2. Failing to find evidence you strongly expected counts heavily against a part.

Punton and Welle (2015b, pp. 6 to 7) set out four tests based on certainty and uniqueness, with examples from the Ghana campaign. In this course's reading, evidence A behaves like a hoop test and evidence B like a smoking gun.

## Cautions

- Write down why you chose each number. A reader should be able to disagree with a specific judgement, not just the result.
- Whether a piece of evidence is surprising depends on knowing the context well, and the judgement is partly subjective (2015b, p. 7). Record where each piece of evidence came from and how you judged it, so others can see where judgement came in (2015b, p. 7).
- The conclusion for the whole mechanism is limited by its weakest part (2015b, p. 7).

---

**Sources**

Punton, M., and Welle, K. (2015a). *Straws-in-the-wind, hoops and smoking guns: What can process tracing offer to impact evaluation?* Institute of Development Studies, Brighton. CDI Practice Paper 10, April 2015. https://opendocs.ids.ac.uk/opendocs/handle/20.500.12413/5997

Punton, M., and Welle, K. (2015b). *Applying process tracing in five steps*. Institute of Development Studies, Brighton. CDI Practice Paper 10 Annex, April 2015. https://opendocs.ids.ac.uk/opendocs/handle/20.500.12413/5997

For the Bayesian reasoning in more depth, see section 2 of the [annotated bibliography](../bibliography/annotated-bibliography.md), "Tests, rival explanations and Bayesian reasoning".
