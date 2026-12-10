# -*- coding: utf-8 -*-
from datetime import date

from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestMstFiscalYearSequence(TransactionCase):

    def _sequence(self, prefix, suffix=False, implementation='standard', ranges=()):
        return self.env['ir.sequence'].create({
            'name': 'MST FY test',
            'prefix': prefix,
            'suffix': suffix,
            'padding': 4,
            'implementation': implementation,
            'use_date_range': bool(ranges),
            'date_range_ids': [(0, 0, r) for r in ranges],
        })

    def _fiscal_years(self):
        return [
            {'date_from': '2025-04-01', 'date_to': '2026-03-31', 'prefix': '2025-26', 'suffix': 'A'},
            {'date_from': '2026-04-01', 'date_to': '2027-03-31', 'prefix': '2026-27', 'suffix': 'B'},
        ]

    def test_range_prefix_per_fiscal_year(self):
        for impl in ('standard', 'no_gap'):
            seq = self._sequence('INV/%(prefix)s/', implementation=impl, ranges=self._fiscal_years())
            self.assertEqual(seq.next_by_id(sequence_date=date(2025, 6, 1)), 'INV/2025-26/0001')
            self.assertEqual(seq.next_by_id(sequence_date=date(2026, 3, 31)), 'INV/2025-26/0002')
            self.assertEqual(seq.next_by_id(sequence_date=date(2026, 4, 1)), 'INV/2026-27/0001')

    def test_suffix_with_odoo_date_codes(self):
        seq = self._sequence('S%(range_y)s/', '/%(suffix)s-%(range_month)s', ranges=self._fiscal_years())
        self.assertEqual(seq.next_by_id(sequence_date=date(2025, 9, 15)), 'S25/0001/A-04')

    def test_next_by_code_uses_context_date(self):
        seq = self._sequence('PO/%(prefix)s/', ranges=self._fiscal_years())
        seq.code = 'mst.fy.test.code'
        number = seq.with_context(ir_sequence_date='2026-05-10').next_by_code('mst.fy.test.code')
        self.assertEqual(number, 'PO/2026-27/0001')

    def test_without_date_range(self):
        seq = self._sequence('X%(prefix)s/', '%(suffix)s')
        self.assertEqual(seq.next_by_id(), 'X/0001')

    def test_auto_created_range_has_no_prefix(self):
        seq = self._sequence('INV/%(prefix)s/')
        seq.use_date_range = True
        self.assertEqual(seq.next_by_id(sequence_date=date(2025, 6, 1)), 'INV//0001')

    def test_percent_in_range_prefix_is_literal(self):
        seq = self._sequence('INV/%(prefix)s/', ranges=[
            {'date_from': '2025-01-01', 'date_to': '2025-12-31', 'prefix': '50%(year)s'}])
        self.assertEqual(seq.next_by_id(sequence_date=date(2025, 6, 1)), 'INV/50%(year)s/0001')

    def test_escaped_code_stays_literal(self):
        seq = self._sequence('A%%(prefix)s/%(prefix)s/', ranges=self._fiscal_years())
        self.assertEqual(seq.next_by_id(sequence_date=date(2025, 6, 1)), 'A%(prefix)s/2025-26/0001')

    def test_sequences_without_codes_unchanged(self):
        seq = self._sequence('SO/%(range_year)s/', ranges=self._fiscal_years())
        self.assertEqual(seq.next_by_id(sequence_date=date(2025, 6, 1)), 'SO/2025/0001')

    def test_preview_finds_range_by_start_date(self):
        seq = self._sequence('INV/%(prefix)s/', ranges=self._fiscal_years())
        prefix, _suffix = seq.with_context(ir_sequence_date_range='2026-04-01')._get_prefix_suffix()
        self.assertEqual(prefix, 'INV/2026-27/')
