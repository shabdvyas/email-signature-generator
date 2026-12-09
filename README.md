# Email Signature Generator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Offline](https://img.shields.io/badge/Offline-Yes-brightgreen)

Generate clean, professional email signatures in HTML and plain text — no account, no website, fully offline.

## Features

- Three styles: `simple`, `modern`, and `minimal`
- HTML signature ready to paste into Gmail / Outlook settings
- Plain-text version for clients that don't render HTML
- Optional phone, company, and website fields
- Demo mode previews all three styles at once

## How to Run

```bash
python3 email_signature_generator.py --name "Shabd Vyas" --title "Junior AI Engineer" \
  --company "Shin Craft Motion" --email shabdvyas9@gmail.com --website shabdvyas.in

# Preview every style
python3 email_signature_generator.py --demo
```

## Example Output

```
=== HTML signature (paste into your mail settings) ===
<div style="border-left:3px solid #2563eb;padding-left:12px;font-family:Arial,sans-serif;">
<p style="margin:0;font-size:15px;font-weight:bold;color:#111827;">Shabd Vyas</p>
<p style="margin:0;font-size:13px;color:#4b5563;">Junior AI Engineer</p>
<p style="margin:0;font-size:13px;color:#2563eb;">Shin Craft Motion</p>
<p style="margin:4px 0 0;font-size:12px;color:#6b7280;">
<a href="mailto:shabdvyas9@gmail.com">shabdvyas9@gmail.com</a> | <a href="https://shabdvyas.in">shabdvyas.in</a></p>
</div>

=== Plain-text signature ===
Shabd Vyas
Junior AI Engineer
Shin Craft Motion
----------
Email: shabdvyas9@gmail.com
Website: shabdvyas.in
```

## Author

**Shabd Vyas** — Junior AI Engineer
