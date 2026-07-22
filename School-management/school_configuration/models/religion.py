from odoo import fields, models, api


class Religion(models.Model):
    _name = 'religion.model'
    _description = "Religion"

    name= fields.Char(string="Religion")