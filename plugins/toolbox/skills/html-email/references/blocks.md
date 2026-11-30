# Email building blocks

Copy these and change the content. Everything is inline-styled and table-based on purpose (see SKILL.md for why). Keep each block's structure; change colours, text and sizes freely.

## Contents
- Defaults
- Skeleton (letter style / card style)
- Text: heading, paragraph, list, quote/callout
- Button
- Image
- Divider and spacer
- Two columns (key details)
- Signature
- Footer note
- Things to avoid

## Defaults

Use these unless the user's instructions say otherwise.

| Token | Value |
|---|---|
| Font | `font-family:Arial,Helvetica,sans-serif` (for a classic letter feel: `Georgia,'Times New Roman',serif`) |
| Body text | `font-size:16px;line-height:24px;color:#1f2937` |
| Muted text | `font-size:13px;line-height:20px;color:#6b7280` |
| Heading | `font-size:22px;line-height:30px;font-weight:bold;color:#111827` |
| Accent (links, buttons) | `#2563eb` |
| Content width | 600px |
| Page background | `#ffffff` (letter) or `#f3f4f6` with a white card (card) |

Pick colours with enough contrast (dark text on light background). Always write colours as 6-digit hex - some clients ignore names and short hex.

## Skeleton

**Letter style** (default for business/personal mail - looks like a nicely typeset message):

```html
<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>SUBJECT</title></head>
<body style="margin:0;padding:0;background-color:#ffffff;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#ffffff;">
  <tr>
    <td align="left" style="padding:24px 16px;">
      <table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;">
        <!-- BLOCKS GO HERE, one <tr><td>...</td></tr> each -->
      </table>
    </td>
  </tr>
</table>
</body>
</html>
```

**Card style** (for announcements, invitations, newsletters-to-friends): same skeleton, but outer background `#f3f4f6`, `align="center"` on the outer cell, and the inner table gets `style="width:100%;max-width:600px;background-color:#ffffff;border:1px solid #e5e7eb;border-radius:8px;"` with blocks padded `0 32px`. Optionally a coloured top band:

```html
<tr><td style="background-color:#2563eb;height:6px;font-size:0;line-height:0;border-radius:8px 8px 0 0;">&nbsp;</td></tr>
```

## Text

Each block is one row. Put the padding on the `<td>`, not on `<p>` margins (Outlook ignores many margins).

```html
<!-- Heading -->
<tr><td style="padding:0 0 12px 0;font-family:Arial,Helvetica,sans-serif;font-size:22px;line-height:30px;font-weight:bold;color:#111827;">Heading text</td></tr>

<!-- Paragraph -->
<tr><td style="padding:0 0 16px 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#1f2937;">
Paragraph text with a <a href="https://example.com" style="color:#2563eb;text-decoration:underline;">link</a> and <strong>bold</strong> words.
</td></tr>

<!-- List -->
<tr><td style="padding:0 0 16px 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#1f2937;">
  <ul style="margin:0;padding:0 0 0 22px;">
    <li style="margin:0 0 6px 0;">First item</li>
    <li style="margin:0 0 6px 0;">Second item</li>
  </ul>
</td></tr>

<!-- Callout / highlighted note -->
<tr><td style="padding:0 0 16px 0;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
    <tr><td style="background-color:#eff6ff;border-left:4px solid #2563eb;padding:14px 16px;font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:22px;color:#1e3a8a;">
      Important note text.
    </td></tr>
  </table>
</td></tr>
```

## Button

A table cell with a background colour, not a styled `<div>` - it survives Outlook and pasting. Keep labels short and specific ("Confirm attendance", not "Click here").

```html
<tr><td style="padding:8px 0 24px 0;">
  <table role="presentation" cellpadding="0" cellspacing="0" border="0">
    <tr><td bgcolor="#2563eb" style="background-color:#2563eb;border-radius:6px;">
      <a href="https://example.com/LINK-HERE" style="display:inline-block;padding:12px 24px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:20px;font-weight:bold;color:#ffffff;text-decoration:none;border-radius:6px;">Button label</a>
    </td></tr>
  </table>
</td></tr>
```

## Image

Only public `https://` URLs. Always set `width`, `alt` and `display:block`. If no URL was given, use `https://placehold.co/600x300?text=IMAGE` and list it as a placeholder in the report.

```html
<tr><td style="padding:0 0 16px 0;">
  <img src="https://example.com/image.jpg" width="600" alt="Describe the image" style="display:block;width:100%;max-width:600px;height:auto;border:0;border-radius:6px;">
</td></tr>
```

## Divider and spacer

```html
<tr><td style="padding:8px 0 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #e5e7eb;font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table></td></tr>

<tr><td style="height:24px;font-size:0;line-height:0;">&nbsp;</td></tr>
```

## Two columns (key details: date / place, label / value)

Use for short facts. Don't put long paragraphs in columns - they get cramped on phones.

```html
<tr><td style="padding:0 0 16px 0;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:22px;color:#1f2937;">
    <tr>
      <td width="140" valign="top" style="padding:6px 12px 6px 0;color:#6b7280;">When</td>
      <td valign="top" style="padding:6px 0;"><strong>Friday, 12 Dec, 18:00</strong></td>
    </tr>
    <tr>
      <td width="140" valign="top" style="padding:6px 12px 6px 0;color:#6b7280;border-top:1px solid #f3f4f6;">Where</td>
      <td valign="top" style="padding:6px 0;border-top:1px solid #f3f4f6;">Office, 3rd floor</td>
    </tr>
  </table>
</td></tr>
```

## Signature

Use the name, role, company and contacts the user gave - never invent them. If none were given, end with the sign-off and name only (or "[Your name]" if even the name is unknown).

```html
<tr><td style="padding:8px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#1f2937;">
  Best regards,<br>
  <strong>Name Surname</strong><br>
  <span style="font-size:14px;line-height:20px;color:#6b7280;">Role, Company<br>
  <a href="mailto:name@example.com" style="color:#6b7280;text-decoration:underline;">name@example.com</a> &middot; +1 555 000 0000</span>
</td></tr>
```

## Footer note (optional, card style)

```html
<tr><td style="padding:24px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;color:#9ca3af;">Small print, address or "You're receiving this because...".</td></tr>
```

## Things to avoid

- `<style>` blocks, `class=`, `id`-based styling, external CSS, web fonts, `<script>`, forms, video, SVG, CSS background images.
- `display:flex|grid`, `float`, `position`, negative margins.
- Images as the only carrier of important text (many clients block images by default).
- Emoji in headings is fine if the user asks; don't add them unprompted.
- Long unbroken URLs in visible text - use link text instead.
