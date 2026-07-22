from odoo import fields, models,api


class Laboratory(models.Model):
    _name = 'laboratory.model'
    _description = "Laboratory Model"
    _rec_name = ''

    peas_id = fields.Integer(string="Id",default=1)
    blood = fields.Char(string="Blood group", required=True)
    insurance = fields.Char(string="Insurance Company ", required=True)
    pluse = fields.Integer(string="pluse rate",default=1)
    Oxygen = fields.Char(string="Oxygen rate", required=True)
    B_pressure  = fields.Char(string="Blood pressure", required=True)
    weight = fields.Integer(string="weight(KG)",default=1)
    family = fields.Char(string="Family", required=True)
    # date = fields.Char(string="DOB")
    # p_report = fields.Selection([("positive", 'Positive'), ("negative", 'Negative')], string="Report")



    peasant_id = fields.Many2one('peasants.model', string='peasants')


    # @api.onchange('peasant_id.peasants_id')
    # def onchange_peasant_id(self):
    #     for rec in self:
    #         check_pas = ''
    #         if rec.peasant_id.peasants_id:
    #             check_pas = rec.peasant_id.peasants_id
    #         rec.peas_id = check_pas

    # @api.depends('peasant_ids.birth')
    # def _compute_dete_id(self):
    #     for rec in self:
    #         check_date = ''
    #         if rec.peasant_ids.birth:
    #             check_date = rec.peasant_ids.birth
    #         rec.date = check_date



