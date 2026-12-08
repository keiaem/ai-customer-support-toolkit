import unittest
from app import analyze


class TicketTests(unittest.TestCase):
    def test_login(self):
        self.assertEqual(analyze('Cannot log in')['categories'], ['Account & Login'])

    def test_german_billing(self):
        self.assertEqual(analyze('Meine Rechnung')['categories'], ['Billing & Payment'])

    def test_technical(self):
        self.assertEqual(analyze('An error occurred')['categories'], ['Technical Issue'])

    def test_multiple(self):
        self.assertEqual(len(analyze('Password and invoice')['categories']), 2)

    def test_priority(self):
        self.assertEqual(analyze('Dringend Hilfe')['priority'], 'High')
        self.assertEqual(analyze('Hello')['priority'], 'Normal')

    def test_redaction(self):
        result = analyze('Email a@example.com and b@example.org')
        self.assertEqual(result['emails_redacted'], 2)
        self.assertEqual(result['redacted_text'], 'Email [EMAIL REDACTED] and [EMAIL REDACTED]')

    def test_general(self):
        self.assertEqual(analyze('Hello')['categories'], ['General Inquiry'])

    def test_empty(self):
        with self.assertRaises(ValueError):
            analyze('  ')


if __name__ == '__main__':
    unittest.main()
