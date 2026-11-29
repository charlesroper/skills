# Alt text guidance and sources

This reference supports the alt-text skill. It summarizes first-party guidance; the linked sources are the authority. The skill's procedure and checklist apply this material.

## Purpose and context

Useful alt text gives the same information or function as the image, for that page, in as few words as accuracy allows. WCAG 2.2 asks for a text alternative that "serves the equivalent purpose" ([WCAG 2.2 Understanding 1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)). The HTML Standard applies a blunt test: replacing every image with its `alt` should not change the meaning of the page ([HTML Standard, General guidelines](https://html.spec.whatwg.org/multipage/images.html#general-guidelines)).

Context decides the wording. The same image can need different words in different places: a bird's exact appearance may matter on a natural-history site and be irrelevant on a council homepage ([W3C Images Tutorial](https://www.w3.org/WAI/tutorials/images/); [WebAIM, Alternative Text](https://webaim.org/techniques/alttext/)). Write for the reader's task, not for an inventory of pixels.

## Informative images

Describe the meaning or content the image adds, not its visual surface. "A red bicycle leaning against a wall" is usually better than "an image with pixels showing a bicycle". Literal detail is justified only when the image's content is the information, as in a scientific record or a product photograph ([W3C Images Tutorial, Informative images](https://www.w3.org/WAI/tutorials/images/informative/)).

The alt should not repeat text that already appears next to the image. If the caption names the subject, use the alt for what the caption cannot show: appearance, colour, position, material, setting or condition ([WebAIM, Alternative Text](https://webaim.org/techniques/alttext/)).

## Decorative images and empty alt

`alt=""` tells assistive technology to ignore the image. It is correct only when the image is:

- pure decoration or visual formatting ([HTML Standard, A purely decorative image](https://html.spec.whatwg.org/multipage/images.html#a-purely-decorative-image-that-doesn't-add-any-information));
- a visual restatement of adjacent text ([HTML Standard, A graphical representation of surrounding text](https://html.spec.whatwg.org/multipage/images.html#a-graphical-representation-of-some-of-the-surrounding-text));
- one piece of a larger picture carried by other images ([HTML Standard, A group of images](https://html.spec.whatwg.org/multipage/images.html#a-group-of-images-that-form-a-single-larger-picture-with-no-links));
- not intended for users, such as a tracking pixel ([HTML Standard, An image not intended for the user](https://html.spec.whatwg.org/multipage/images.html#an-image-not-intended-for-the-user)).

Leave the attribute in place. Omitting `alt` can make a screen reader announce the file name ([W3C Images Tutorial, Decorative images](https://www.w3.org/WAI/tutorials/images/decorative/)). A caption that only names or titles the image does not make the image decorative; the HTML Standard says the alt "must not be empty" in that case ([HTML Standard, Ancillary images](https://html.spec.whatwg.org/multipage/images.html#ancillary-images)).

## Images of text

An image used for text must carry the same words in its `alt` ([HTML Standard, Images of text](https://html.spec.whatwg.org/multipage/images.html#text-that-has-been-rendered-to-a-graphic-for-typographical-effect); [W3C Images Tutorial, Images of text](https://www.w3.org/WAI/tutorials/images/textual/)). A decorative text banner used as a heading gets the heading words, without "banner" or "image of". A scanned illustration with an embedded caption needs both: transcribe the words because they exist only as pixels, then describe the drawing if it carries information the words do not.

WCAG prefers real text to images of text ([WCAG 2.2 Understanding 1.4.5](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html)). That does not require rebuilding historic images, but it does mean their words belong in the `alt`.

## Captions and redundancy

Paraphrase and supplement a caption; do not copy it. The HTML Standard warns that "text that would be a good caption is not generally suitable as replacement text" ([HTML Standard, A key part of the content](https://html.spec.whatwg.org/multipage/images.html#a-key-part-of-the-content); [WebAIM, Figure and figcaption](https://webaim.org/techniques/alttext/)). A visible caption is not automatically a text alternative: WCAG defines a text alternative as text that is programmatically associated with the non-text content ([WCAG 2.2, text alternative](https://www.w3.org/TR/WCAG22/#dfn-text-alternative)).

Use the alt for what the caption does not say. Reusing the caption's key noun is acceptable when the alt must identify the subject out of context, provided the rest adds information.

## Functional images

If the image is the only content of a link or button, the alt describes the action or destination, not the picture: "Print this page", not "printer" ([W3C Images Tutorial, Functional images](https://www.w3.org/WAI/tutorials/images/functional/); [HTML Standard, A link or button containing nothing but the image](https://html.spec.whatwg.org/multipage/images.html#a-link-or-button-containing-nothing-but-the-image)). When the link already contains text that describes the destination, the image adds nothing and takes `alt=""`.

## Complex and sole-content images

A complex image, such as a chart, diagram or map, needs a short alt and a longer description nearby. The alt identifies the image and its main point; the long description carries the detail. Prefer visible page text or a linked description to an enormous `alt` ([W3C Images Tutorial, Complex images](https://www.w3.org/WAI/tutorials/images/complex/)). The old `longdesc` attribute is deprecated ([WebAIM, Complex images](https://webaim.org/techniques/alttext/)).

When the image is the whole page, the alt must substitute for the page's text. The HTML Standard calls this "a key part of the content" and requires text that can serve as a substitute for the image ([HTML Standard, A key part of the content](https://html.spec.whatwg.org/multipage/images.html#a-key-part-of-the-content)). A caption-style label is not enough.

## Length and detail

Match the length to the image's role:

- a few words for an ancillary image ([W3C Images Tutorial, Informative images](https://www.w3.org/WAI/tutorials/images/informative/));
- one or two sentences for a content image ([WebAIM, Alternative Text](https://webaim.org/techniques/alttext/); [RNIB, How can I write alt text?](https://www.rnib.org.uk/campaign-with-us/alt-text-campaign/how-can-i-write-alt-text/));
- a longer visible description when the image is the page or is complex ([HTML Standard, A key part of the content](https://html.spec.whatwg.org/multipage/images.html#a-key-part-of-the-content); [W3C Images Tutorial, Complex images](https://www.w3.org/WAI/tutorials/images/complex/)).

Detail should match the audience. Species, place and date can be meaningful on a natural-history archive and noise on a marketing page ([W3C Images Tutorial](https://www.w3.org/WAI/tutorials/images/)).

GOV.UK reaches the same conclusion from the publishing side: describe the image "as though there is no image on the page", and do not use an image to convey information that is missing from the text ([GOV.UK, Images](https://www.gov.uk/guidance/content-design/images)). Its blank alt field advice applies to its own publishing platform, which supplies captions and body text elsewhere; it is not a rule for handwritten pages.

## Sources

- [W3C Web Accessibility Initiative, Images Tutorial](https://www.w3.org/WAI/tutorials/images/)
- [WCAG 2.2 Understanding 1.1.1, Non-text Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)
- [WCAG 2.2, Text alternative definition](https://www.w3.org/TR/WCAG22/#dfn-text-alternative)
- [HTML Standard, Images](https://html.spec.whatwg.org/multipage/images.html#alt)
- [WebAIM, Alternative Text](https://webaim.org/techniques/alttext/)
- [GOV.UK, Content design: images](https://www.gov.uk/guidance/content-design/images)
- [RNIB, How can I write alt text?](https://www.rnib.org.uk/campaign-with-us/alt-text-campaign/how-can-i-write-alt-text/)
