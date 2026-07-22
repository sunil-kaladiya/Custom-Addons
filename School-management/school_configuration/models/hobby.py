from odoo import fields, models, api


class Hobby(models.Model):
    _name = 'hobby.model'
    _description = "Hobby"

    name= fields.Char(string="Hobby")