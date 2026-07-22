from odoo import models, fields, api

class StudentFee(models.Model):
    _name = 'school.student.fee'
    _description = 'Student Fee'

    student_id = fields.Many2one('students.model', string="Student Name")
    class_id = fields.Many2one('class.model', string="Class")
    address = fields.Char(string="Address")
    p_date = fields.Date(string='Payment Date')
    py_code = fields.Char(string='Payment Code')
    aca_year = fields.Char(string='Academy Year')

    fee_amount = fields.Float(string="Fee Amount")
    exam_fee = fields.Float(string="Exam Fee")
    other_fee = fields.Float(string="Other Fee")
    total_fee = fields.Float(string="Total Fee",compute="_compute_total_amount")
    amo_pay = fields.Float(string="Amount Pay")
    due_amount = fields.Float(string="Due Amount",compute="_compute_due_amount")

    p_address = fields.Char(string="Pickup Address")
    transport = fields.Boolean(string="Transport")
    transport_km = fields.Integer(string="Transport KM")
    transport_fee = fields.Float(string="Transport Fee")

    hostel = fields.Boolean(string="hostel")
    hos_fee = fields.Float(string="Hostel Fee")

    payment_mode = fields.Selection([
        ('cash', 'Cash'),
        ('online', 'Online'),
    ], string="Payment Mode")

    @api.onchange('class_id')
    def _onchange_class_id(self):
        if self.class_id:
            fee = self.env['school.class.fee'].search([
                ('class_id', '=', self.class_id.id)
            ], limit=1)

            if fee:
                self.fee_amount = fee.fee_amount
            else:
                self.fee_amount = 0

    @api.onchange('class_id')
    def _onchange_hostel_id(self):
        if self.class_id:
            fee = self.env['school.class.fee'].search([
                ('class_id', '=', self.class_id.id)
            ], limit=1)

            if fee:
                self.hos_fee = fee.hostel_fee
            else:
                self.hos_fee = 0

    @api.onchange('transport_km')
    def _onchange_transport_km(self):
        if self.transport_km:
            fee = self.env['school.transport.fee'].search(
                [('k_miter', '>=', self.transport_km)],
                order='k_miter asc',
                limit=1
            )
            if fee:
                self.transport_fee = fee.fee_amount
            else:
                self.transport_fee = 0

    @api.depends('fee_amount', 'exam_fee', 'other_fee', 'transport_fee', 'transport')
    def _compute_total_amount(self):
        for rec in self:
            total = (
                    rec.fee_amount +
                    rec.exam_fee +
                    rec.other_fee
            )
            if rec.transport:
                total += rec.transport_fee
            elif rec.hostel:
                total += rec.hos_fee
            rec.total_fee = total

    @api.depends('amo_pay','total_fee')
    def _compute_due_amount(self):
        for rec in self:
            total = (
                    rec.total_fee - rec.amo_pay
            )
            rec.due_amount = total


