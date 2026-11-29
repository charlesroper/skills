---
name: alt-text
description: >-
  Write, review and audit alt text for content images in web pages, Markdown
  documentation, CMS content and email. Covers informative, decorative,
  functional, text and complex images, with W3C, WHATWG, WebAIM and GOV.UK
  guidance.
---

# Alt text for content images

Write, review and audit `alt` text for images that carry information or function. The detailed principles and citations are in [references/guidance.md](references/guidance.md).

## Scope

Covers content images in HTML, Markdown, CMS content and email:

- informative images, images of text, complex images and sole-content images;
- decorative images and images inside links or buttons.

For SVG icon systems, chart data tables, image contrast, or a full WCAG audit, use the same principles but provide the data or long description outside `alt`.

## Procedure

### 1. Establish context

Read the page or document around each image. Identify:

- what the image shows;
- what a reader would miss without it;
- the nearby heading, caption, body text and link text;
- the link or button destination when the image is interactive.

If you cannot see the image, stop and ask for the image or a description. Never invent visible detail from a filename, metadata or surrounding text.

*Completion: every image has a stated purpose, its surrounding text is known, and no detail is invented.*

### 2. Classify the image role

Assign one role to each image:

| Role | Test | What the alt must do |
| --- | --- | --- |
| Informative | Carries information that is not in nearby text. | Give the information, not an inventory of pixels. |
| Decorative | Adds no information or repeats nearby text. | Use `alt=""`. |
| Functional | Sits inside a link or button. | Name the action or destination. |
| Image of text | Contains words that are not available as text. | Transcribe the words. |
| Complex | Chart, diagram or map whose detail exceeds a short phrase. | Give a short alt and provide a long description nearby. |
| Sole content | The image is the page or the whole document. | Give enough text to replace the page. |

When roles combine, satisfy the role that carries the reader's task, then add the information the other role requires. For example, a linked image of text needs both the destination and the words.

*Completion: every image has one role and a one-line reason for it.*

### 3. Draft or audit

**Draft.** Write the alt with the **Rules** below. Apply the project's writing policy, `AGENTS.md` writing rules, or the `writing-well` and `style-guardian` skills when they are present, for voice, spelling and typography. The alt-text rules decide what the text alternative must contain.

*Completion: every image has an alt that passes the replacement test in the checklist.*

**Audit.** Inventory every source that emits an `<img>`: HTML, HTM, PHP, Nunjucks, Markdown and CMS templates. Do not rely on the built output alone, and include repeated inline copies in layouts. Record the current alt, or note that the attribute is missing. Classify each image, test the current text against the rules, and propose a replacement. Report a table:

| Image or location | Role | Current alt | Problem | Proposed alt |
| --- | --- | --- | --- | --- |

Flag images you cannot see instead of guessing.

*Completion: every source file type that emits an image is included, the inventory count matches a repo-wide search for `<img`, every image in scope is accounted for, every problem cites a rule, and every proposed change has a replacement.*

### 4. Verify

Run the checklist below on every image. For a draft, the replacement test is the final gate. For an audit, the proposed alt is the final gate.

*Completion: every checklist item passes, or the exception is stated.*

## Rules

- **Write for purpose.** Give the information or function the image contributes, not a literal list of everything visible.
- **Omit the medium unless it matters.** Do not start with "image of", "photo of" or "picture of"; screen readers already announce the graphic.
- **Do not repeat the caption.** Use the alt for what the caption cannot show. Quote visible text only when that text exists only inside the image.
- **Transcribe images of text.** The alt contains the same words as the image. Add a description when the image also carries a drawing or scene.
- **Match length to role.** A word or phrase for an ancillary image; one or two sentences for a content image; a longer description for a sole-content or complex image, preferably as visible text.
- **Use empty alt deliberately.** `alt=""` is correct for decoration, a visual restatement of nearby text, one part of an image group, or content not meant for users. Never omit the attribute; a missing alt can make a screen reader announce the filename.
- **Describe the destination in a link.** If the image is the only content of a link or button, the alt names the action or destination.
- **Keep the page's voice.** Follow the project's writing policy and house style when present, without letting style rules add redundant caption text or remove required image text.

## Examples

| Image and context | Role | Alt |
| --- | --- | --- |
| Photo of a leaf with a blotch mine; the caption names the species. | Informative | `Green leaf with a large brown blotch mine running along its midrib.` |
| Scan of a botanical illustration with an embedded caption; the scan is the whole page. | Sole content | `Botanical illustration of an oak twig whose shoots are swollen into green horns. Caption in the illustration reads: Ram's horn galls, Andricus aries, on an oak twig, Sedlescombe, East Sussex, 11 December 2001.` |
| Text banner reading "Background information", used as the page heading. | Image of text | `Background information` |
| Decorative divider rule between sections. | Decorative | `alt=""` |
| Logo inside a link to the home page. | Functional | `Home` |
| Bar chart of visitor numbers; the same figures are in a table below. | Complex | `Bar chart showing visitor numbers rising from 2019 to 2025. The figures are in the table below.` |

## Verification checklist

Before delivering alt text, verify every item:

1. **Context:** The image's purpose and surrounding text are known.
2. **Role:** Each image has one role and a stated reason.
3. **Replacement:** Replacing the image with its alt leaves the page's meaning intact.
4. **Redundancy:** The alt does not repeat the caption or adjacent text, except for words that exist only in the image.
5. **Image text:** Every word that exists only in the image appears in the alt.
6. **Length:** The alt matches the role and stays as short as accuracy allows.
7. **Empty alt:** Every `alt=""` has a valid reason; no image has a missing alt.
8. **Links:** An image that is the only content of a link describes the destination.
9. **Invention:** No visible detail is guessed.
10. **Voice:** Project spelling, terminology and voice are applied where a policy exists.
11. **Coverage:** The audit inventory includes every source type that emits an image and every repeated inline copy.

The detailed principles and citations are in [references/guidance.md](references/guidance.md).
