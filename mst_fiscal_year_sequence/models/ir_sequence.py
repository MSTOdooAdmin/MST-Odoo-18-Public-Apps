# -*- coding: utf-8 -*-
import re

from odoo import fields, models

# %(prefix)s / %(suffix)s, but not an escaped %%(prefix)s
_AFFIX_CODE = re.compile(r'(?<!%)((?:%%)*)%\((prefix|suffix)\)s')
# context key: {sequence id: (prefix, suffix)} of the date range a number is taken from
_CTX_KEY = 'mst_fy_sequence_range_affixes'


class IrSequence(models.Model):
    _inherit = 'ir.sequence'

    def _get_range_affixes(self, date_range=None):
        """Prefix and suffix of the date range the number comes from ('' when there is none)."""
        self.ensure_one()
        affixes = (self.env.context.get(_CTX_KEY) or {}).get(self.id)
        if affixes:
            return affixes
        # no number being drawn from a range (e.g. a preview): find the range by its start date
        range_start = date_range or self.env.context.get('ir_sequence_date_range')
        if self.use_date_range and range_start:
            seq_range = self.env['ir.sequence.date_range'].sudo().search([
                ('sequence_id', '=', self.id),
                ('date_from', '=', fields.Date.to_date(range_start)),
            ], limit=1)
            if seq_range:
                return seq_range.prefix or '', seq_range.suffix or ''
        return '', ''

    def _get_prefix_suffix(self, date=None, date_range=None):
        """Odoo's prefix/suffix interpolation, plus %(prefix)s and %(suffix)s of the date range."""
        self.ensure_one()
        if not _AFFIX_CODE.search(self.prefix or '') and not _AFFIX_CODE.search(self.suffix or ''):
            return super()._get_prefix_suffix(date=date, date_range=date_range)

        values = dict(zip(('prefix', 'suffix'), self._get_range_affixes(date_range)))

        def substitute(text):
            if not text:
                return text
            # the range's text is inserted as is: a '%' in it is escaped for the interpolation
            return _AFFIX_CODE.sub(
                lambda m: m.group(1) + values[m.group(2)].replace('%', '%%'), text)

        # let Odoo interpolate the date codes on a copy holding the substituted texts
        sequence = self.new({
            'name': self.name,
            'prefix': substitute(self.prefix),
            'suffix': substitute(self.suffix),
        })
        return super(IrSequence, sequence)._get_prefix_suffix(date=date, date_range=date_range)


class IrSequenceDateRange(models.Model):
    _inherit = 'ir.sequence.date_range'

    prefix = fields.Char(trim=False, help="Inserted where the sequence's prefix or suffix uses %(prefix)s")
    suffix = fields.Char(trim=False, help="Inserted where the sequence's prefix or suffix uses %(suffix)s")

    def _next(self):
        affixes = dict(self.env.context.get(_CTX_KEY) or {})
        affixes[self.sequence_id.id] = (self.prefix or '', self.suffix or '')
        return super(IrSequenceDateRange, self.with_context(**{_CTX_KEY: affixes}))._next()
