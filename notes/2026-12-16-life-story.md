# Life Story

*Elepod pod categories — concept summary, 2026-12-16*

## The question

Filing a real vault against the Person taxonomy turned up content with no home: a personal journal kept over decades, an autobiography timeline, notes on values, resolutions and gratitude, and memories such as a TV show loved as a child. Interests came closest, but none of its narrower concepts fit, and a journal is not a hobby. Separately, Work had just gained "bios", which left personal (non-work) biographies with nowhere to go but a professional category.

## What was decided

- **Life Story** (`podcat:LifeStory`) is a new concept beneath Interests, whose description already covered "what you are like". It holds journals and diaries, an autobiography or life timeline, memoirs and written memories, personal reflections such as values, resolutions and gratitude, and biographies written for personal rather than professional use.
- **Why beneath an area rather than a new one.** A fifteenth Person area was considered, but rule 5 makes adding one a deliberate decision, and Interests already describes the domain. Beneath it, Life Story passes rule 2: a search on Interests would otherwise lump a person's journal in with their hobbies, and that is a separation users care about.
- **Its name is singular** under rule 4, since it names an uncountable domain.
- **Work narrows to professional bios.** Work's description now reads "resume/CV and professional bios" and points to Life Story for personal biographies. Life Story points back.
- **The favorites themselves stay where they were.** A show, a hobby or a team loved in childhood is still tagged Sports & Entertainment or Hobbies & Topics; Life Story holds the written story and memories. A user who wants everything from one period together adds a user tag. Personality keeps self-assessment instruments and points to Life Story for journals and reflections.
- **No form.** Life Story's template names only the contact-info member shape. A journal's content is its note and its files.

## Changes

- `pod-categories.ttl`: the new concept, and the Interests, Work and Personality descriptions.
- `pod-category-templates.ttl`: `ctpl:LifeStoryTemplatePod`.
- `README.md`: the Life Story bullet, the same three descriptions, and the template counts (now 134, of which 105 declare no tool).
- `core-files.md`, `example.md`: the template count.
- `notes/open-items.md`: the inner-life item, raised and settled the same day, is not carried.
