---
name: jame-audiobook
description: "Produce a complete Thai long-form audiobook or narrated manga-style story with one landscape cover. Use for คลิปนิยายยาว, นิยายเสียง, or a complete 3–5 hour story. Use this route for long narrated videos."
---

# Thai audiobook

## Choose the image route

Honor the user's explicit choice for this workflow or their saved preference. If neither exists, ask which route they want and wait for their choice before selecting an image model or generating artwork. You can write the script, plan and briefs while waiting.

1. **Draw Things Local / Z-Image Turbo 6-bit.** Use this package's default local model if selected. Run the read-only `python scripts/produce.py doctor` before any installation or download. Reuse the installed CLI and weights offline. If the CLI, weights or a prerequisite is missing, name it and wait for explicit approval before installing or downloading it. If the user declines, continue with the script, plan and briefs and pause artwork until suitable assets are available.
2. **Continue without the bundled workflow's local model.** Continue the script, plan and briefs without downloading or using Z-Image Turbo. Use `import-art` for fresh user-supplied images or fresh output from a compatible already-available generator the user explicitly selects. Pause artwork until such inputs are available.

Use only the route selected by the user. Automatic installations, downloads and cloud fallback are prohibited.

Thai Edge-TTS is the online narration service. It supplies SentenceBoundary timing for Kanit Bold subtitles shaped with libass/HarfBuzz.

Example request

> ทำคลิปนิยายเสียงจบเรื่อง แนวแฟนตาซีจีน ความยาว 3–5 ชั่วโมง

Follow [setup and commands](README.md) and the [plan format](references/plan.md). Run this package's CLI with the caller's production directory. Write new episode-owned drafts inside the `work` directory reported by `begin`. Keep caller-supplied manuscripts, model and font files, and reusable original rig inputs outside that directory.

- Write and register the original title, distinct premise and ending, then author the complete story in ordered chapters. Open with the title once and enter the story immediately. Keep chapter names out of the narration. Estimate from a spoken sample and balance fresh scenes to reach the target. Use the script once in order.
- Use a 3–5 hour default and a 2-hour minimum. Extremely long uploads must fit the 12-hour and 256 GB limits. Select a layout from [cover layouts](references/layouts.md). Generate one landscape image and review the same cover at 1920×1080 and 320×180 with a timestamp overlay simulation.
- After artwork review and `check-batch`, run `render ID --preview` and listen to up to 75 seconds of the real timing and Thai subtitle style. Render the full master. Check opening, mid-story, chapter transitions and ending before `approve`. Chapters in YouTube metadata come from measured narration offsets when at least three chapters meet the interval rules.
- The composed `cover_master.png` is the still used in the video and the thumbnail source.

Use only newly generated full-bleed scene art. Review with [artwork acceptance criteria](references/artwork.md), then bind the approval to the rendered version with `approve`.

After final review, run local `preflight`. For an authorized final Private upload use [Studio and retention](references/studio.md). For local-only, artwork-only, or preview work, stop at the requested local artifact. After a saved Private verification the CLI retains the episode README and removes episode-owned media and state.
