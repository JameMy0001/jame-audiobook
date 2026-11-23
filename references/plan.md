# Production plan

Provide one UTF-8 JSON object per episode. Run `begin` first, then author the source and run `prepare ID PATH`. Keep generated scripts and art inside the episode's `work` directory. A passed `check-batch` binds the exact plan and reviewed art, so rerun the gate after a revision.

Common fields

| Field | Value |
| --- | --- |
| `title` | YouTube title, one line, up to 100 characters |
| `story_title` | Optional canonical story title for comparison when it differs from the SEO title |
| `series` | Optional recurring series or shared story name. Use a distinct title and incident per episode |
| `premise` | Distinguishing premise, up to 360 characters, retained in local history |
| `description` | Thai YouTube description. Leave space for generated metadata |
| `tags` | List of individual tags, subject to YouTube's 500-character total |
| `ai_disclosure` | Boolean, optional, defaults to true |
| `plot` | Object with specific `hook`, `conflict`, `turn`, and `ending` strings |
| `visual` | Object with specific `subject`, `action`, `setting`, `shot`, and `palette` strings |
| `duration_seconds` | Optional `[minimum, maximum]` measured in seconds |

Keep subtitle phrases short enough to fit one or two lines. The examples show field structure and use abbreviated dialogue.

Use `art_brief` for the text-free generation prompt. Choose the exact layout name from [layouts.md](layouts.md), then set `headline`, optional `subhead`, and optional `accent` (`ivory`, `gold`, `lavender`, `ice`). Supply chapters in the sequence they will be spoken. Chapter `name` is for YouTube Chapters. Open narration with the story title once. Default Thai voice is `th-TH-NiwatNeural`, with `th-TH-PremwadeeNeural` supported. The default duration is 10,800–18,000 seconds.

Additional fields

```json
{
  "duration_seconds": [10800, 18000],
  "voice": "th-TH-NiwatNeural",
  "layout": "ตัวเอกขวา · ฮุกซ้าย",
  "art_brief": "Serious Donghua, an apprentice at the flooded archive, lantern held on the right, quiet left and lower-left",
  "headline": "หอจดหมายเหตุน้ำหลาก",
  "subhead": "ตะเกียงดวงสุดท้าย",
  "accent": "gold",
  "chapters": [
    {"name": "รอยน้ำบนผนัง", "narration": ["ขอเชิญรับฟังนิยายเรื่องหอจดหมายเหตุน้ำหลาก", "ตะเกียงส่องรอยน้ำจางบนผนัง"]}
  ]
}
```

Write the whole story before rendering the master. Preview checks the initial audio and captions with the actual composed cover. When the measured narration misses the requested range, edit the story and prepare a new version. The audio cache reuses matching phrases from the same episode where possible.
