#!/usr/bin/env python3
"""Email Signature Generator - build professional HTML + plain-text email signatures offline.

Usage:
    python3 email_signature_generator.py --name "Shabd Vyas" --title "Junior AI Engineer" \
        --company "Shin Craft Motion" --email shabdvyas9@gmail.com --website shabdvyas.in
    python3 email_signature_generator.py --demo
"""
import argparse
import html as html_mod


def build_signature(name, title="", company="", email="", phone="", website="", style="modern"):
    """Return (html_signature, plain_signature) for the given details."""
    lines_html = [f'<p style="margin:0;font-size:15px;font-weight:bold;color:#111827;">{html_mod.escape(name)}</p>']
    if title:
        lines_html.append(f'<p style="margin:0;font-size:13px;color:#4b5563;">{html_mod.escape(title)}</p>')
    if company:
        lines_html.append(f'<p style="margin:0;font-size:13px;color:#2563eb;">{html_mod.escape(company)}</p>')
    contact = []
    if email:
        contact.append(f'<a href="mailto:{html_mod.escape(email)}">{html_mod.escape(email)}</a>')
    if phone:
        contact.append(html_mod.escape(phone))
    if website:
        contact.append(f'<a href="https://{html_mod.escape(website)}">{html_mod.escape(website)}</a>')
    if contact:
        lines_html.append(f'<p style="margin:4px 0 0;font-size:12px;color:#6b7280;">{" | ".join(contact)}</p>')

    if style == "modern":
        border = "border-left:3px solid #2563eb;padding-left:12px;"
    elif style == "minimal":
        border = "padding-left:0;"
    else:  # simple
        border = "border-top:2px solid #111827;padding-top:8px;"
    html_sig = f'<div style="{border}font-family:Arial,sans-serif;">' + "".join(lines_html) + "</div>"

    plain = [name]
    if title:
        plain.append(title)
    if company:
        plain.append(company)
    plain.append("-" * max(10, len(name)))
    if email:
        plain.append(f"Email: {email}")
    if phone:
        plain.append(f"Phone: {phone}")
    if website:
        plain.append(f"Website: {website}")
    return html_sig, "\n".join(plain)


def main():
    parser = argparse.ArgumentParser(description="Generate a professional email signature.")
    parser.add_argument("--name", default="Shabd Vyas")
    parser.add_argument("--title", default="Junior AI Engineer")
    parser.add_argument("--company", default="Shin Craft Motion")
    parser.add_argument("--email", default="shabdvyas9@gmail.com")
    parser.add_argument("--phone", default="")
    parser.add_argument("--website", default="shabdvyas.in")
    parser.add_argument("--style", choices=["simple", "modern", "minimal"], default="modern")
    parser.add_argument("--demo", action="store_true", help="Show all three styles")
    args = parser.parse_args()

    if args.demo:
        for style in ("simple", "modern", "minimal"):
            html_sig, plain = build_signature(args.name, args.title, args.company,
                                              args.email, args.phone, args.website, style)
            print(f"=== {style.upper()} (HTML) ===\n{html_sig}\n")
            print(f"=== {style.upper()} (plain text) ===\n{plain}\n")
        return

    html_sig, plain = build_signature(args.name, args.title, args.company,
                                      args.email, args.phone, args.website, args.style)
    print("=== HTML signature (paste into your mail settings) ===")
    print(html_sig)
    print("\n=== Plain-text signature ===")
    print(plain)


if __name__ == "__main__":
    main()
