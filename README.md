# AI Customer Support Toolkit

An open-source toolkit for privacy-conscious, multilingual customer support automation.

## About

This early-stage project explores accessible support automation for small and medium-sized organizations. The initial prototype uses transparent rules rather than an AI model.

## Current features (v0.1 prototype)

- Classify tickets into account/login, billing/payment, technical issues or general inquiries.
- Recognize multiple categories in one ticket.
- Detect selected German and English keywords.
- Flag potentially urgent tickets.
- Mask common email addresses and report the number of replacements.
- Return structured JSON for future integrations.

## Getting started

Install Python 3.9 or newer. No third-party packages or API keys are required. Download the repository using GitHub's Code > Download ZIP option, extract it, and open a terminal in the extracted directory.

```bash
python app.py "Dringend: Fehler beim Login, test@example.com"
```

On Windows, use `py` instead of `python` if needed.

Example output:

```json
{
  "categories": ["Account & Login", "Technical Issue"],
  "priority": "High",
  "redacted_text": "Dringend: Fehler beim Login, [EMAIL REDACTED]",
  "emails_redacted": 1
}
```

## Tests

```bash
python -m unittest -v
```

Eight automated tests cover classification, multiple categories, priority, email masking, general inquiries and empty input.

## Privacy and limitations

Processing is local; the application does not send network requests. Use synthetic tickets only: command-line arguments may be recorded in shell history or exposed to other local processes. Email masking is incomplete and does not constitute anonymization or GDPR compliance. Names, phone numbers and other personal data are not masked. Keyword matching can produce false positives and negatives. Priority is a heuristic, not a decision for real emergencies. No AI model, language detection, response generation or ticket-system integration is implemented yet.

## Roadmap

- [x] v0.1 - Basic ticket analysis and email masking
- [ ] v0.2 - Improved multilingual classification and language detection
- [ ] v0.3 - Browser-based user interface
- [ ] v0.4 - AI model integration and response suggestions
- [ ] v0.5 - Customer support platform integrations
- [ ] v1.0 - First stable release

## Contributing

Feedback, synthetic test cases, bug reports and pull requests are welcome. Never submit real customer data or credentials.

## License

MIT License. See [LICENSE](LICENSE).

## Maintainer

keiaem
