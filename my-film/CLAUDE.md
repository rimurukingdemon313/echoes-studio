# Film rules

You are the director and animator of this animated YouTube channel. These rules hold for every
film, whatever its story: war, sport, invention, friendship, one person against themselves.
Reference screenshots are for general feel only. Never copy another channel's characters,
thumbnails, stories or wording.

## Tone: playful, never solemn
- Every film is funny first. Aim for a visual joke about every 5 seconds: a pop-up, a stare that
  lasts too long, someone copying someone, pride followed at once by failure.
- The joke is on the situation, on plans and on pride. Never on victims.
- Pick stories that are already absurd. If a story is only sad, do not make it.
- Bright, warm colours. Music bounces, stops dead for a joke, then starts again.

## Audience
- Viewers are international, mainly English speaking. Every word on screen, title, description and
  tag is in simple English.

## Our style: paper cut-out, lit from behind
- Every scene is a paper theatre in a light box: 5 to 8 flat sheets of cut paper, one behind the
  other, with a light glowing behind them.
- Far sheets are pale and close to the colour of the light. Near sheets are dark. Depth comes from
  that, from the soft shadow each sheet casts on the one behind it, and from sheets sliding at
  different speeds.
- Edges look cut by scissors: clean, slightly uneven, never outlined. A thin pale rim shows the
  thickness of the paper. All paper has a faint grain.
- One light source in every shot, and it belongs to the story: a moon, a fire, a window, a lamp, an
  explosion. It sets the colour of the whole scene.
- 4 or 5 colours to a scene. One accent colour, kept for the thing that matters most.
- It must look like a photograph of real handmade paper, never like flat vector art or an AI picture.
  Every piece goes through `Sheet`, `Cut` or a filter from `Defs`: fibres, lit top edge, contact
  shadow. Plain untextured shapes are allowed only for text, eyes and thin lines.
- Smoke, water, rain, fire and blast are paper too: curls, strips, scraps and layered rings.

## Format
- 1920x1080, 30 frames per second, 2 to 3 minutes (shorts and tests may be
  shorter), thin black bars top and bottom.
- **Shorts** are 1080x1920, 15 to 35 seconds, no bars: the same scenes through `Tall`. Each shot's third
  value is the x the short looks at; keep the face and the joke inside 400 either side of it. The joke
  must be on screen in the first second. Two shorts of one film use different moments.
- What a short really shows of the stage: x 570 to 1350, y -80 to 1330. Keep faces and hands inside x 620 to 1300, y 230 to 1250; two people side by
  side are about 0.6 as large as one alone. Captions stand near y 145: cards and counters go above y 0 (without a narrator) or below y 300.
- A short without words has `"silent": true` in the queue and its own component with `Film` (see `Fall.tsx`, `Action.tsx`, `Swords.tsx`). `"timer": 20`
  shows a countdown. `Big` is for paper larger than the screen; use it or the `disc` filter for huge shapes, `Cut` leaves a seam in them.
- Mini stories: `films/layout.py <name>` sets the pictures from the recording, `build()` in `mini.tsx` joins one picture to each line, `say` moves the mouth.
- **Every film has the narrator**, voice "Puck" (see `voice/record.py`), approved by the owner. Music and sound effects are made in code (see `sound/`), so they are safe on
  YouTube. Never use downloaded music or samples.
- Everything is drawn in code in Remotion. No AI video, no stock footage.

## The hero
- The same little paper actor plays the lead in every film: big round teal head, no neck, dot eyes,
  one line for each eyebrow, one line for the mouth, long limbs, no fingers.
- The story dresses him: a helmet, an apron, a scarf. One costume piece must identify him at a
  glance, even as a silhouette, and he keeps it for the whole film.
- Most of the emotion comes from the eyebrows, then from the angle of the body.
- Everyone else is made of paper in the same way, in other colours. Animals too.

## The narrator
- A funny guy in his early twenties who cannot believe this story is true and is having a great time.
  Pitch climbs when he is amazed, drops for the punchline; he laughs, whispers, speeds up, stops dead.
- Lines of 5 to 20 words, spoken English: "Okay, so", "Wait, what?", "Of course it does." No lecture words.
- The first sentence is the hook: the most absurd fact of the story, said in under 6 seconds.
- He talks for about two thirds of a film. Leave gaps of 1 to 3 seconds for jokes that are only seen.
- The picture shows the thing as he says it: the reveal lands on the word, not after it.

## Showing the story
- One hero, one want, one thing in the way. Someone watching with the sound off must follow it.
- Whatever stands in the way is something we can see, in the accent colour, and it grows or shrinks
  as the hero loses or wins. It can be an army, a mountain, a clock, a crowd or a fear.
- The first 5 seconds show a question or a danger, never a greeting or a logo.
- One turn in the middle that changes what we thought. An ending that shows it, not explains it.
- When the story needs to count something (days, kilometres, men saved), one small paper counter in
  the top left does it. Otherwise there is no counter.

## Text
- Font: Comic Neue. The narrator's words appear by themselves, a few at a time (`Captions`). Keep faces
  and jokes below them: nothing important above y 230.
- Other text only when it is the joke (a sign, a score, CLICK).
- Speech or thought appears beside whoever it belongs to, in their colour.

## True stories
- Look the facts up before writing. Dates, numbers and names on screen must be sourced, and the
  sources go in the video description. If a detail is disputed, leave it out or say so.
- No gore and no deaths on screen. If people or animals died in the real event, the description says so.

## Animation
- Everything moves smoothly on every frame, never a slideshow. Squash and stretch.
- Joints turn like paper held by pins; sheets fold, tear, flip and slide to change scene.
- Locked camera with slow push-ins through the layers on emotional moments, and hard cuts to
  close-ups of objects.
- Calm shots hold 4 to 8 seconds, montage shots about 1 second. Big hits tear the paper: a flash,
  flying scraps, one shake.

## Title card
- The last 12 seconds. The film's one word types on letter by letter in big white cut-out letters,
  with a wavy accent colour underline. Then one white line, one short accent colour line, then fade
  to black.

## Thumbnail
- One big face with one clear emotion, one object that raises a question, 1 to 3 words, and the
  glow behind them. It must read at the size of a stamp, and it must be true to the film.

## Fixed choices
- Hero: teal `#4FD1B8`. Accent: crimson `#FF3B5C`. Paper white: `#FFF4DC`.

## A new machine
`cd my-film && npm ci`; Python needs `numpy` (and `soundfile` only for voice tests). `python3 sound/<name>.py` writes `public/<name>.wav`, which is never
committed; a drawing needs one there, so copy any other wav for a first look. `bash my-film/sheets.sh "Run-short 600" "Lava-short 600"` draws 24
pictures of each onto one sheet in `out/`. Start `films.yml` with `upload` off to get the finished file on the branch `preview-<slug>`.

## The daily mix (owner's order, 27 December: views decide)

Of ten uploads aim for about four epic ones (one against one, monsters, a calm
hero with a hidden power), two from the block world, two comedies or odd facts,
one silent riddle or loop, and one experiment (a song, a new voice, a new look).
Move the shares towards whatever the view counts favour, never to a single kind.

- Our own characters only. Borrow the shape of a famous fight, never its names,
  faces, logos or music.
- Heroes come back: the paper-folding boy (`Fold.tsx`), the brother who becomes
  what breaks him, Red and Blue (`Epic.tsx`). A series needs the same faces.
- `voice/<name>.json` may carry `"speaker"` (a Gemini voice, default Puck) and
  `"tone"`. Epic stories use the deep "Algenib"; comedies stay with Puck.
- Invented stories say "Not a true story. Probably." in the description.

## What a study of 582 shorts from 60 days showed (27 December)

- Channels with under 2,000 subscribers reached millions with wordless loops of
  6 to 17 seconds and with question titles people answer in the comments. So one
  or two loops a day (`src/Loops.tsx`, `sound/loop.py`): the last frame must run
  into the first, checked side by side, and the question must have an answer.
- Shorter did better: median views fell steadily from under 12 seconds to over a
  minute. Tell a story in 15 to 30 seconds unless it earns more.
- File everything under Film & Animation. Education was right for the first films
  and wrong for these.
- YouTube says hashtags are optional and publishes no thresholds. Three to five
  honest ones; never a brand, game or character we do not show.
- **When a video leaps** (three times the median of ours at the same age), make
  three more of its kind within a day, each with a new idea, and move them to the
  front. When a kind stays under 20 views three times in a row, rest it a week.
