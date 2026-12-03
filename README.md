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

## Online verification
The production server prefers Groq's `openai/gpt-oss-20b` when `GROQ_API_KEY` is present. Existing `GEMINI_API_KEY` is used otherwise or as fallback. No key is read from the browser. To enable Groq, create a key in the Groq Console and put it in Vercel > Settings > Environment Variables > Production, then redeploy. The public GET `/api/verify` reports provider names and the verifier version, never credentials.

Voice Practice and Ma'am Mock also offer **Quick check · no XP**. It runs locally, checks the class's known grammar traps and certain simple Park paraphrases, and never claims a complete AI grade. An unavailable or invalid AI response never awards XP.

Production stays on the existing `speakscene-picture-coach` Vercel project. Vercel functions use the 20-second limit in `vercel.json`.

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

The QA script covers source assets, browser entry point, quick grammar feedback and mocked online routing. Live provider and microphone checks are separate. Run `node qa_test.js` to see the current result.
