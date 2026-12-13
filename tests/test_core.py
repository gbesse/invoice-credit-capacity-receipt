import unittest
from invoice_credit_capacity_receipt import run
fixture = {'balances': [{'invoice': 'x', 'currency': 'EUR', 'balance': 100}], 'credits': [{'invoice': 'x', 'currency': 'EUR', 'credit': 'a', 'amount': 101}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'rows': [{'invoice': 'x', 'currency': 'EUR', 'credits': 101, 'balance': 100, 'excess': 1}]})
    
    def test_other_currency_is_missing_balance(self):
        r=run({"balances":[{"invoice":"x","currency":"EUR","balance":100}],
               "credits":[{"invoice":"x","currency":"USD","credit":"a","amount":1}]})
        self.assertIsNone(r["rows"][0]["excess"])
