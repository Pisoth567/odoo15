from odoo import models, fields

class Travel(models.Model):
    _name = 'travel.travel'
    _description = 'Travel Information'

    name = fields.Char(string="Name", required=True)
    description = fields.Char(string="Destination")
    start_date = fields.Date(string="Start Date")
    out_date = fields.Date(string="End Date")
