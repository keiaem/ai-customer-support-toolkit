"""Local, rule-based support ticket analysis."""
import argparse
import json
import re

EMAIL = re.compile(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}')
RULES = {
    'Account & Login': r'\b(login|log in|password|account|passwort|konto|anmelden)\b',
    'Billing & Payment': r'\b(payment|refund|invoice|billing|zahlung|rechnung|erstattung)\b',
    'Technical Issue': r'\b(error|bug|crash|fehler|absturz)\b',
}


def analyze(text: str) -> dict:
    if not text.strip():
        raise ValueError('Ticket must not be empty.')
    redacted, count = EMAIL.subn('[EMAIL REDACTED]', text)
    categories = [name for name, pattern in RULES.items()
                  if re.search(pattern, redacted, re.IGNORECASE)]
    urgent = re.search(r'\b(urgent|asap|dringend|sofort|hacked|gehackt)\b', redacted, re.IGNORECASE)
    return {'categories': categories or ['General Inquiry'],
            'priority': 'High' if urgent else 'Normal',
            'redacted_text': redacted, 'emails_redacted': count}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ticket', help='Synthetic support ticket text')
    args = parser.parse_args()
    try:
        print(json.dumps(analyze(args.ticket), ensure_ascii=False, indent=2))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
