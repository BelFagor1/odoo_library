from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
import re

class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'
    _inherit = ['mail.thread', 'mail.activity.mixin']  

    name = fields.Char(string='Назва книги', required=True, tracking=True)
    author = fields.Char(string='Автор', required=True, tracking=True)
    isbn = fields.Char(string='ISBN', tracking=True)

    status = fields.Selection([
        ('available', 'В наявності'),
        ('borrowed', 'Видана'),
        ('lost', 'Втрачена')
    ], default='available', string='Статус', tracking=True)

    borrower_id = fields.Many2one('res.partner', string='Хто взяв', tracking=True)
    due_date = fields.Date(string='Дата повернення', tracking=True)

    days_left = fields.Integer(string='Днів до повернення', compute='_compute_days_left')

    @api.depends('due_date', 'status')
    def _compute_days_left(self):
        today = fields.Date.today()
        for book in self:
            if book.due_date and book.status == 'borrowed':
                book.days_left = (book.due_date - today).days
            else:
                book.days_left = 0

    @api.constrains('isbn')
    def _check_isbn(self):
        for record in self:
            if record.isbn:
                clean = re.sub(r'\D', '', record.isbn)
                if len(clean) not in (10, 13):
                    raise ValidationError(_("ISBN має містити 10 або 13 цифр!"))

    def action_borrow(self):
        self.ensure_one()
        if self.status != 'available':
            raise ValidationError(_("Книгу не можна видати в цьому статусі."))
        self.status = 'borrowed'

    def action_return(self):
        self.ensure_one()
        self.write({
            'status': 'available',
            'borrower_id': False,
            'due_date': False,
        })