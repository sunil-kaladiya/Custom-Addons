from odoo import fields, models, api


class Languages(models.Model):
    _name = 'languages.model'
    _description = "Languages"
    _rec_name = 'name'

    name= fields.Char(string="Languages")

    class_ids = fields.One2many('class.model', 'lang_id', string='Class')
