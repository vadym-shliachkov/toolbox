---
name: html-email
description: Turn text and instructions into a polished, ready-to-send HTML email (business or personal - announcements, letters, updates, invitations, follow-ups, thank-you notes) that pastes cleanly into Spark Mail and still renders in Gmail, Outlook and Apple Mail, plus a subject line and preview text. Use this whenever the user gives some text and asks to make it an email, "format this as an email", "make a nice HTML email", "design an email for...", wants an email template or layout, or wants to paste a good-looking email into Spark, Gmail or Outlook - even if they never say "HTML".
---

# HTML email

Turn the user's text and instructions into one self-contained HTML email file, a subject line and preview text, ready to paste into **Spark Mail**.

## Why the rules below exist

The email is pasted into Spark's composer and then read in whatever client the recipient uses (Gmail, Outlook desktop, Apple Mail, phones). Both steps are hostile to modern web HTML:

- Spark's composer and Gmail drop `<style>` blocks, classes and `<head>` content, so **every style must be inline** on the element it affects.
- Outlook desktop renders with Word: no flexbox, grid, `float`, `position`, `max-width` on divs, CSS backgrounds or web fonts. **Tables** are the only layout that survives everywhere.
- Images cannot be embedded from disk when pasting; they must be **public `https://` URLs**. If the user wants an image but gives no URL, leave a clearly marked placeholder and tell them.
- Hidden preheader tricks (`display:none` spans) tend to become visible after pasting into Spark, so the preview text is delivered separately and the **first sentence of the body should work as the preview**.

## Workflow

1. **Read the input.** Separate the *content* (the text to send) from the *instructions* (tone, colours, layout, button, audience, length). If something essential is missing - e.g. they want a button but give no link - use an obvious placeholder (`https://example.com/LINK-HERE`) and mention it, rather than stopping to ask.
2. **Respect the user's words.** The text is theirs: keep wording, facts, names, numbers and sign-off. Fix only clear typos and punctuation. Rewrite, shorten, translate or change tone only when the instructions ask for it. Never invent facts, prices, dates or links.
3. **Plan the structure** from the content: greeting, short paragraphs, headings only if the email is long, lists for real lists, at most one or two buttons for the main action, a signature. Business/personal emails should feel like a well-set letter, not a marketing blast - restrained design unless the user asks for more.
4. **Build the HTML** from the blocks in `references/blocks.md` (read it before writing). Start from the skeleton there, then add blocks. Apply the user's colours/fonts if given; otherwise use the neutral defaults in that file.
5. **Check it** with the linter, and fix every error it reports:
   ```bash
   python <skill-dir>/scripts/lint_email.py <path-to-email.html>
   ```
6. **Save** as `<short-slug>.html` in the folder the user named, otherwise in the current working directory (e.g. `team-offsite-invite.html`). If revising an email from earlier in the conversation, overwrite the same file.
7. **Report back** in this shape:

   ```
   **Subject:** <subject, under ~60 characters, specific, no clickbait>
   **Preview text:** <35-90 characters that complement, not repeat, the subject>
   **File:** <link to the .html file>

   **To send from Spark:** <copy steps, below>
   ```
   Then list any placeholders the user still needs to fill (links, image URLs).

## Getting it into Spark

Offer the clipboard script - it puts the email on the clipboard as rich HTML (with a plain-text fallback), so the user just presses Ctrl+V / Cmd+V in a new Spark message:

```powershell
powershell -NoProfile -STA -File <skill-dir>/scripts/copy_html.ps1 <path-to-email.html>
```

Run it for the user when they ask to copy it (Windows only). Otherwise give the manual route: open the `.html` file in a browser, press Ctrl+A then Ctrl+C, and paste into the Spark composer. Paste the subject into Spark's subject field separately.

## Revisions

When the user asks for changes ("make the button green", "shorter", "add a P.S."), edit the existing file, re-run the linter, and report only what changed plus the subject/preview if they changed.
