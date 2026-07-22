from odoo import  api, fields, models
from odoo.exceptions import UserError

class Sale_order(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):

        if not self.env.user.has_group('brand_v18.group_allow_confirm_sale_order'):
            raise UserError('You are not allowed to confirm sale order')

        return super().action_confirm()

