# SpeakScene v2 QA report

## Automated checks

**43 assertions passed, 0 failed. In addition, four API smoke checks passed: GET returns 405, missing API key returns 503, a valid mocked model response returns 200, and a low-confidence response is downgraded from `correct` to `partly_correct`.** The suite checks image asset paths, all three themes, teacher flows for four images, no-blink event handling, phone/laptop interim sync, mic fallback, assignment constraints, API wiring, structured-output requirements, rate limiting, timeout handling, and deterministic grammar traps.

## Rule-level test cases

| Student transcript | Expected local result |
|---|---|
| `Laura riding a pink bicycle.` | Flag missing `is` |
| `Laura is riding a pink bicycle.` | No missing-`is` warning |
| `Jim and Beth is talking.` | Flag plural `are` |
| `Jim and Beth are talking.` | No plural-agreement warning |
| `Rosie is walking with his grey dog.` | Flag `his` / `her` |
| `Rosie is walking with her grey dog.` | No pronoun warning |
| `Tom and Nia are sitting above a carpet.` | Flag wrong preposition |
| `Tom and Nia are sitting on a mat.` | No preposition warning |
| `He is taking a coffee.` | Flag unnatural phrase |
| `He is drinking a cup of coffee.` | No coffee-phrase warning |

## Student-simulation scenarios reviewed

1. A nervous beginner can answer one Ma'am question at a time.
2. A wrong answer does not unlock the next question.
3. A semantically correct paraphrase can pass without matching a memorized sentence.
4. A correct meaning with a material grammar error is not a full pass.
5. An unrelated sentence is not accepted just because it contains a picture keyword.
6. Missing `is` / `are` is surfaced while the student speaks.
7. Female pronoun misuse is surfaced.
8. `above a mat` and `taking a coffee` are surfaced.
9. A full-image response is prompted to cover the sky, weather and background.
10. If the AI endpoint is not configured or is unreachable, the answer remains unverified and no XP is awarded.

## Important limitations

- The browser runtime in this build environment blocked local Chromium navigation, so a full graphical end-to-end browser test and physical microphone test were not completed here.
- The API route is syntax-checked and its method / missing-auth behavior is unit-tested. On Vercel production, AI Gateway can use the automatic `VERCEL_OIDC_TOKEN`; local development can use `AI_GATEWAY_API_KEY`. A live model response test still requires a deployed, authenticated endpoint.
- Web Speech API support and quality depend on the browser, device, microphone permission and speech service. The typing fallback is available.
- A transcript cannot establish vocal confidence, body language or actual pronunciation. The /20 score is explicitly labelled as a practice estimate, not Ma'am's official mark.
- This work used a 43-check automated QA pass and student-simulation scenarios. It did not launch 40 independent human or autonomous agents; that would be an inaccurate claim.