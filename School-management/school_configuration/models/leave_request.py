from odoo import models, fields,api

class LeaveRequest(models.Model):
    _name = 'leave.request'
    _description = 'Leave Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string="Leave Subject", required=True)

    employee_id= fields.Many2one('school.employee', string="Teacher",
                                 domain=[('role', '=', ('teacher','rector','clerk','accountant','peon'))])


    leave_type = fields.Selection([
        ('sick', 'Sick Leave'),
        ('casual', 'Casual Leave'),
        ('emergency', 'Emergency Leave'),
    ], string="Leave Type")

    from_date = fields.Date(string="From Date")

    to_date = fields.Date(string="To Date")

    total_days = fields.Integer(string='Total Days',compute='_compute_total_day',store=True)

    reason = fields.Text(string="Reason")

    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], default='draft', tracking=True)

    def action_open_leave_email_wizard(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Send Email',
            'res_model': 'employee.leave.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'active_id': self.id
            }
        }

    def action_send_email(self):
        self.state = 'submitted'

    def action_approve(self):
        self.state = 'approved'
        self.message_post(
            body="Leave Approved by Principal"
        )

    def action_reject(self):
        self.state = 'rejected'
        self.message_post(
            body="Leave Rejected by Principal"
        )

    @api.depends('from_date','to_date')
    def _compute_total_day(self):
        for rec in self:
            if rec.from_date and rec.to_date:
                diff = rec.to_date - rec.from_date
                rec.total_days = diff.days + 1
            else:
                rec.total_days = 0









    # def action_sub(self):
    #
    #     self.state = 'submitted'
    #
    #
    #     principal = self.env['school.employee'].search([
    #         ('role', '=', 'principal')
    #     ], limit=1)
    #
    #     if principal and principal.email:
    #
    #         user = self.env['res.users'].search([
    #             ('login', '=', principal.email)
    #         ], limit=1)
    #
    #         if user:
    #             self.message_subscribe(
    #                 partner_ids=[user.partner_id.id]
    #             )
    #
    #             self.message_post(
    #
    #                 body=f'''
    #                     <b>New Leave Request Submitted</b><br/>
    #
    #                     Employee: {self.employee_id.name}<br/>
    #                     Leave Type: {self.leave_type}<br/>
    #                     From: {self.from_date}<br/>
    #                     To: {self.to_date}
    #                 ''',
    #
    #                 subject='Leave Request',
    #
    #                 partner_ids=[user.partner_id.id],
    #
    #                 message_type='notification',
    #
    #                 subtype_xmlid='mail.mt_comment',
    #             )
    #
    #             self.activity_schedule(
    #
    #                 'mail.mail_activity_data_todo',
    #
    #                 user_id=user.id,
    #
    #                 summary='Leave Approval',
    #
    #                 note=f'''
    #                     Please review leave request
    #                     for {self.employee_id.name}.
    #                 '''
    #             )

    # def action_sub(self):
    #     self.state = 'submitted'
    #     principal = self.env['school.employee'].search([
    #         ('role', '=', 'principal')
    #     ], limit=1)
    #
    #     if principal and principal.email:
    #         mail_values = {
    #             'subject': 'New Leave Request',
    #
    #             'body_html': f'''
    #                    <p>Hello Principal,</p>
    #
    #                    <p>A leave request has been submitted.</p>
    #
    #                    <p>
    #                        Employee: {self.employee_id.name}<br/>
    #                        Leave Type: {self.leave_type}<br/>
    #                        From Date: {self.from_date}<br/>
    #                        To Date: {self.to_date}
    #                    </p>
    #
    #                    <p>Please review the request.</p>
    #                ''',
    #
    #             'email_to': principal.email,
    #         }
    #
    #         mail = self.env['mail.mail'].create(mail_values)
    #         mail.send()
    #
    # def action_approve(self):
    #
    #     self.state = 'approved'
    #     if self.employee_id.email:
    #         mail_values = {
    #             'subject': 'Leave Approved',
    #
    #             'body_html': f'''
    #                    <p>Hello {self.employee_id.name},</p>
    #
    #                    <p>Your leave request has been approved.</p>
    #                ''',
    #
    #             'email_to': self.employee_id.email,
    #         }
    #
    #         mail = self.env['mail.mail'].create(mail_values)
    #         mail.send()
    #
    #
    #
    # def action_reject(self):
    #     self.state = 'rejected'
    #     if self.employee_id.email:
    #         mail_values = {
    #             'subject': 'Leave Rejected',
    #
    #             'body_html': f'''
    #                    <p>Hello {self.employee_id.name},</p>
    #
    #                    <p>Your leave request has been rejected.</p>
    #                ''',
    #
    #             'email_to': self.employee_id.email,
    #         }
    #
    #         mail = self.env['mail.mail'].create(mail_values)
    #         mail.send()















 # def action_sub(self):
 #        self.state = 'submitted'
 #        principal = self.env['school.employee'].search([
 #            ('role', '=', 'principal')
 #        ], limit=1)
 #
 #        if principal:
 #            self.message_post(
 #
 #                body=f'''
 #                    Leave request submitted by
 #                    <b>{self.employee_id.name}</b>.
 #                ''',
 #
 #                subject='New Leave Request',
 #
 #                partner_ids=[],
 #
 #                message_type='comment',
 #
 #                subtype_xmlid='mail.mt_comment',
 #            )
 #        if principal:
 #
 #            user = self.env['res.users'].search([
 #                ('login', '=', principal.email)
 #            ], limit=1)
 #
 #            if user:
 #                self.message_subscribe(
 #                    partner_ids=[user.partner_id.id]
 #                )
 #
 #                self.message_post(
 #
 #                    body=f'''
 #                        Leave request submitted by
 #                        <b>{self.employee_id.name}</b>.
 #                    ''',
 #
 #                    subject='New Leave Request',
 #
 #                    partner_ids=[user.partner_id.id],
 #
 #                    message_type='notification',
 #
 #                    subtype_xmlid='mail.mt_comment',
 #                )
