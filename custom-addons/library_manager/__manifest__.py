{
    'name': 'Library Manager',
    'version': '17.0.1.0.0',
    'summary': 'Облік книг у бібліотеці',
    'description': 'Модуль для управління книгами, видачею та поверненням.',
    'author': 'Ivan',
    'depends': ['base', 'contacts'],
    'data': [
        'security/library_security.xml',
        'security/ir.model.access.csv',
        'views/library_book_views.xml',
        'views/library_menu.xml',
    ],
    'installable': True,
    'application': True,
}