# Updating worksheet

Use this when you want to state, in numbers, how far a piece of evidence should move your confidence in an explanation. The numbers are estimates. Their value is that they make your reasoning visible and open to challenge.

Sources cited: Bennett (2022), "Process tracing for program evaluation"; Befani (2020b), "Diagnostic evaluation and Bayesian updating". Full references are in the [bibliography](../bibliography/annotated-bibliography.md).

## The four quantities

| Quantity | What it means | Your estimate |
|---|---|---|
| Prior | Your confidence that the explanation holds before you see this evidence | |
| Sensitivity | The probability of finding this evidence if the explanation holds (Befani 2020b, p. 502) | |
| Type I error | The probability of finding this evidence if the explanation does not hold (Befani 2020b, p. 502) | |
| Posterior | Your confidence after seeing the evidence, from the formula below | |

Bennett writes the same two probabilities as the likelihood of the evidence if the proposition is true and if it is false (Bennett 2022, p. 212). What matters is their ratio: how much more likely the evidence is under one explanation than under its rivals (Bennett 2022, p. 213).

## The formula

Posterior = (Prior × Sensitivity) ÷ (Prior × Sensitivity + (1 − Prior) × Type I error)

This is Bayes' theorem in the form Bennett gives (Bennett 2022, p. 212), written with Befani's names for the two probabilities.

## Worked example 1: one piece of evidence

Befani's Table 1 (Befani 2020b, p. 502) includes a theory with a prior of 0.50, a sensitivity of 0.90 and a Type I error of 0.10. The formula gives:

(0.50 × 0.90) ÷ (0.50 × 0.90 + 0.50 × 0.10) = 0.45 ÷ 0.50 = 0.90

So the posterior is 0.90, as in the table.

## Worked example 2: several weak pieces

Befani (2020b, p. 511) considers several similar pieces of evidence, each with a sensitivity of 0.6 and a Type I error of 0.4, treated as independent of each other. One alone moves a prior of 0.5 only to 0.6. The table below applies the formula repeatedly, starting from a prior of 0.5. Each row was computed, not estimated.

| Pieces of evidence | Combined likelihood ratio | Posterior |
|---|---|---|
| 1 | 1.50 | 0.600 |
| 2 | 2.25 | 0.692 |
| 3 | 3.38 | 0.771 |
| 4 | 5.06 | 0.835 |
| 5 | 7.59 | 0.884 |
| 6 | 11.39 | 0.919 |
| 7 | 17.09 | 0.945 |
| 8 | 25.63 | 0.962 |
| 9 | 38.44 | 0.975 |
| 10 | 57.67 | 0.983 |

Befani reports six such pieces reaching 0.92 and ten exceeding 0.98 (Befani 2020b, p. 511), which matches the table.

## Before you use your own numbers

- Estimate each probability from inside each explanation: assume it is true, then ask how likely the evidence would be (Bennett 2022, p. 214).
- Be wary of low sensitivity or Type I error values for a theory you or the commissioners want to confirm. Befani notes that confirmation bias tends to push these values down, so for preferred theories high values deserve more trust than low ones (Befani 2020b, pp. 501 to 502).
- Record your reasoning for each estimate in the evidence plan, so a reviewer can disagree with it.
