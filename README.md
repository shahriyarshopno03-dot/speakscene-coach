# SpeakScene Picture Presentation Coach v2

A static, responsive English picture-speaking coach with a Vercel serverless semantic-verification endpoint.

## What changed

- Uses the four original uploaded classroom images at their native 1536-pixel width. The previous app displayed resized 560-pixel AVIF copies. The images are served as WebP without an additional downscale.
- Removed full-app re-rendering from speech-recognition result handlers. Transcript, interim text, mic state, feedback and projector timer update in place to stop the voice-practice screen blinking.
- Removed unconditional XP awards. A practice attempt receives XP only after the AI response says the meaning and grammar both pass, with a confidence and meaning threshold. Missing AI configuration, low confidence, wrong meaning or grammar errors never receive a green Right verdict or XP.
- Added deterministic live warnings for the teacher's named traps: missing `is` / `are`, singular/plural agreement, `his` / `her`, `above` vs `on`, and unnatural `taking a coffee` phrasing.
- Added an AI semantic checker that accepts paraphrases and checks meaning separately from grammar. It returns a concise Bangla explanation, corrections and easy alternative sentences.
- Added a step-by-step Ma'am simulation for all four pictures. The next question remains locked until the current answer passes.
- Added three selectable themes: Midnight, Warm Paper and Ocean Glass.
- Added phone/laptop interim transcript sync without rebuilding the page.
- Kept the assignment studio as word banks, starters, flow guides and a checklist only. It does not generate copy-ready paragraphs.
- Kept the no-look projector mode and freeze rescue cue. The scorecard explicitly states that confidence/body language cannot be judged from a transcript alone.

## Image resolution note

The supplied source files are 1536 pixels wide, not 16K. The app now uses those originals instead of the previous 560-pixel derivatives. AI re-generation was intentionally avoided because it could alter embedded names, object positions and details that the clickable pins must match. Upscaling to 16K would not recreate missing source detail.

## AI verification setup

The semantic verifier is implemented in `api/verify.js`. It calls Vercel AI Gateway with `openai/gpt-4.1-mini` and strict JSON-schema output.

Set this environment variable in the Vercel project for Production (and Preview/Development if needed):

- `AI_GATEWAY_API_KEY` (encrypted/sensitive)

If neither Vercel OIDC nor an API key is available, `/api/verify` returns HTTP 503. The UI deliberately does not mark an answer Right or award XP when the AI verifier is unavailable.

The API key should be created in Vercel AI Gateway and stored only as a Vercel server-side environment variable. Do not put it in browser JavaScript or local storage. The key expiry and spend cap must be approved before creating it.

## Deploy

1. Connect the GitHub integration and push this folder to a repository.
2. Import/link the repository in the existing Vercel project `speakscene-picture-coach`.
3. Add `AI_GATEWAY_API_KEY` to the project environment.
4. Deploy Production.

`vercel.json` sets the verification function region to `bom1` (Mumbai) and gives the function a 20-second maximum duration. Static assets are delivered through Vercel's CDN.

## Browser behavior

- Live recognition uses the browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`) when available.
- Use HTTPS and allow microphone permission. Chrome/Edge are the preferred browsers for this app.
- If recognition is unsupported or permission is denied, the typing fallback remains available.
- The Space key toggles the mic when focus is not in an input, textarea, select or button. Tab is not intercepted because it must remain a keyboard-navigation key.
- Browser speech recognition may use the browser vendor's online speech service. SpeakScene does not save raw audio or store transcripts on its server.

## Local checks

Run:

```bash
node --check app.js
node --check api/verify.js
node qa_test.js
```

The QA script covers image assets, responsive practice flows, microphone behavior, grammar rules, AI verification gates and Gemini fallback behavior. Run `node qa_test.js` to see the current result.

## AI verifier setup (recommended free-tier route)

The app supports a direct Google Gemini Developer API connection so speech checks do not depend on Vercel AI Gateway billing.

1. Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/api-keys).
2. In the Vercel project `speakscene-picture-coach`, open **Settings → Environment Variables**.
3. Add `GEMINI_API_KEY` with the key value for **Production** (and Preview if desired), then save.
4. Redeploy the latest commit. Do not paste the key into GitHub source code or the chat.
5. The backend uses `gemini-3.5-flash-lite` by default for faster, high-throughput checks. If a model is overloaded or rate-limited, it automatically tries `gemini-3.6-flash` and `gemini-3.8-flash`. Optionally set `GEMINI_MODEL` to another model available to your API key; the backup models remain enabled.

When `GEMINI_API_KEY` exists, Gemini is used first. Otherwise the app falls back to Vercel AI Gateway. The free Gemini tier has rate limits and Google states that free-tier input/output content may be used to improve its products. The app sends the speech transcript and picture facts, not raw microphone audio. Do not use the free tier for sensitive personal information.


### Gemini availability fallback

A temporary high-demand response from one Gemini model is not treated as a disconnected API key. The server now tries the configured/default model and then supported Flash backup models for temporary 429/5xx/timeout failures. It never awards XP unless a valid structured verdict passes the meaning, grammar, match and confidence gates. If all models are unavailable, the UI says so and awards no XP.
