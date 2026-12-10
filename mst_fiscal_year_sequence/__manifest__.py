# -*- coding: utf-8 -*-
{
    'name': 'Fiscal Year Sequence',
    'version': '19.0.1.0.0',
    'category': 'Technical',
    'summary': 'Financial year wise document numbering: a prefix and suffix for each sequence date range, e.g. SO/2026-27/0001',
    'description': """
        Fiscal Year Sequence
        ====================
        Adds a Prefix and a Suffix to every date range of a sequence. Use %(prefix)s and
        %(suffix)s in the sequence's own Prefix or Suffix to insert the values of the date
        range the number is taken from, so numbering restarts each financial year.
        
        Example: sequence prefix SO/%(prefix)s/ and a date range 01/04/2026 - 31/03/2027
        with prefix 2026-27 gives SO/2026-27/0001.
    """,
    'author': 'MindSpark Technologies',
    'company': 'MindSpark Technologies',
    'maintainer': 'MindSpark Technologies',
    'website': 'https://www.mindsparktechnologies.com',
    "license": "LGPL-3",
    'depends': ['base'],
    'data': [
        'views/ir_sequence_views.xml',
    ],
    "images": [
        "static/description/banner.png",
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'icon': '/mst_fiscal_year_sequence/static/description/icon.png',
    'license': 'LGPL-3',
}
