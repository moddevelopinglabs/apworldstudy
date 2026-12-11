# AP World History study site

Study guides for *Ways of the World* (Chapters 6 to 8, 1450 to 1900). Plain HTML, CSS, and JavaScript, so it runs on Vercel, GitHub Pages, or straight from the folder.

## Pages

- `index.html`: chapter hub with progress for each chapter and a cumulative quiz across all chapters
- `ch6.html`: Chapter 6, Commerce and Consequence
- `ch7.html`: Chapter 7, Cultural Transformations: Religion and Science
- `ch8.html`: Chapter 8, Atlantic Revolutions, Global Echoes
- `ch9.html`: Chapter 9, Revolutions of Industrialization

Each chapter has section summaries with key points and margin questions, comparison charts, SAQ and written practice with scoring guides, a searchable key terms list with flashcards, and a quiz. Chapters 7 through 9 also have a timeline and a primary sources section. Chapters 8 and 9 also have a matching game in the quiz section (people, groups, ideas, places, and key terms) and printable practice tests; add a `MATCH` list to a chapter's `chN_quiz.py` to give another chapter one.

In every chapter, bold words in the reading sections that match a key term are clickable and open the term's definition in place. A key term can list other forms of the word as a third item, such as `["Zionism", "definition", ["Zionist"]]`, so those forms link too.

Every reading section also has a Listen button that reads it aloud, highlighting each word as it is spoken. The first Listen opens a popup on the page offering two voices:

- **Natural AI voice** (optional): the open-source Kokoro model running in the browser (`assets/tts-worker.js`, loading `kokoro-js` from jsDelivr and the model from Hugging Face once, then cached). Word timing is estimated from each piece's audio length. Two versions, measured on an 8-core laptop:
  - **Graphics card** (WebGPU, full precision, about 310 MB): about 3x faster than real time, so reading never pauses. Offered first when the browser supports WebGPU; if it fails to start, the processor version is used instead.
  - **Processor** (WebAssembly, 8-bit, about 90 MB): about real time with several threads, half that without, so it can pause between sentences.
  - The half-precision GPU model (156 MB) is smaller, but its audio measured noticeably different from the full model, so it isn't used.
- **Device voice**: the browser's built-in text-to-speech (Web Speech API), which reports each word as it is spoken.

A player bar handles pause, previous and next section, stop, speed, voice type, and voice, and continues into the next section. Choices are remembered in the browser.

Parenthetical asides (like this) are read the way a person reads them: as their own piece, a little lower, quicker, and softer. The device voice uses its pitch, rate, and volume settings. Kokoro has no pitch setting, so the aside is generated 12% faster and played 8% slower, which lowers the pitch about a semitone at nearly normal pace, and is played at 80% volume.

`vercel.json` sends the `Cross-Origin-Opener-Policy` and `Cross-Origin-Embedder-Policy` headers so the page is cross-origin isolated, which lets the processor version use several threads (about 1.8 times faster). Anything loaded from another site must allow cross-origin requests (jsDelivr and Hugging Face do).

## Files

- `assets/site.css`: shared styles, including light and dark themes
- `assets/app.js`: shared behavior (progress tracking, flashcards, quizzes, theme toggle, Blooket export)
- `assets/chN-data.js`: each chapter's quiz questions, key terms, and quiz topics
- `assets/blooket-template.xlsx`: Blooket's spreadsheet import template, filled in by the "Export to Blooket" option in each quiz
- `tools/`: the chapter builder and answer-length check (kept off the live site by `.vercelignore`)

Progress, written answers, flashcard progress, missed questions, and best scores are saved in the browser's localStorage only.

## Exporting to Blooket

Every quiz (each chapter and the cumulative one on the hub) has an "Export to Blooket" panel. It uses the topics picked in the quiz setup and offers a CSV ready to upload with Blooket's CSV Import, a filled copy of the Excel template for editing first, or tab-separated rows to paste into cell A3 of the template. Typed-answer questions become multiple choice, with wrong answers taken from other answers in the same chapter. The Excel download loads JSZip from jsDelivr, so it needs an internet connection.

## Adding a chapter

Chapter 8 onward is generated from Python content files, so new chapters match the others:

1. Write `tools/chapters/chN_sections.py` (reading sections), `chN_tools.py` (page text, timeline, charts, sources, SAQs, written practice), and `chN_quiz.py` (quiz, topics, key terms). Copy the Chapter 8 files as a starting point.
2. Run `python3 tools/build_chapter.py N`. It writes `chN.html` and `assets/chN-data.js`, adds the chapter to every page's chapter switcher, and adds a card and data file to the hub.

The build refuses to finish if multiple-choice answers give themselves away by length: a right answer much longer than the wrong ones, the right answer being the longest choice more than 35% of the time (or under 12%, which gives it away the other way), or right answers averaging much longer than wrong ones. Check any data file with `python3 tools/quizcheck.py assets/ch7-data.js`. Chapters 6 and 7 were written before the builder, so edit their HTML and data files directly.

## Practice tests

Printable practice tests copy the format of the class unit tests: 29 multiple choice (the last one about a textbook map), 7 short answer, and an answer key with ANS, PTS, DIF, REF, OBJ, and BLM for each question and "Answer would ideally include" points for each short answer.

1. Write `tools/chapters/chN_tests.py` with three versions (A, B, C) of different questions. Copy the Chapter 8 file as a starting point.
2. Run `python3 tools/build_tests.py N`. It checks answer lengths, spreads the right answers evenly over a to d, and prints `practice/chN-test-{A,B,C}.pdf` and `-key.pdf` with headless Google Chrome.
3. Run `python3 tools/build_chapter.py N` to add the "Practice tests" section to the chapter page.

A version can have fewer short answers. Chapter 9's Version D has 3 (one easy, one moderate, one difficult), to match a test with that layout: give `sa(...)` a `dif=` and `blm=`, and the key and the chapter page's test card follow.
