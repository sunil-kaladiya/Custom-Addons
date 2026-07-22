from odoo import models, fields


class EmployeeLeaveWizard(models.TransientModel):
    _name = 'employee.leave.wizard'
    _description = 'Employee Leave Wizard'

    principal_id = fields.Many2one('school.employee',string="Principal")
    principal_email = fields.Char(string="To")
    subject = fields.Char(string="Subject")
    body = fields.Html(string="Email Body")

    def default_get(self, fields_list):
        res = super().default_get(fields_list)

        active_id = self.env.context.get('active_id')
        leave = self.env['leave.request'].browse(active_id)

        principal = self.env['school.employee'].search([
            ('role', '=', 'principal')
        ], limit=1)

        email_body = f"""
            <p>Dear Principal,</p>

            <p>
                I would like to request leave.
            </p>

            <table cellpadding="5" cellspacing="0">
                <tr>
                    <td><b>Employee</b></td>
                    <td>{leave.employee_id.name}</td>
                </tr>
                <tr>
                    <td><b>Leave Type</b></td>
                    <td>{leave.leave_type}</td>
                </tr>
                <tr>
                    <td><b>From Date</b></td>
                    <td>{leave.from_date}</td>
                </tr>
                <tr>
                    <td><b>To Date</b></td>
                    <td>{leave.to_date}</td>
                </tr>
                <tr>
                    <td><b>Total Days</b></td>
                    <td>{leave.total_days}</td>
                </tr>
                <tr>
                    <td><b>Reason</b></td>
                    <td>{leave.reason}</td>
                </tr>
            </table>
            <br/>
            <p>
                Kindly approve my leave request.
            </p>
            <p>
                Thank You.
            </p>
        """
        if principal:
            res['principal_id'] = principal.id
            res['principal_email'] = principal.email or ''
        res['subject'] = 'Leave Request'
        res['body'] = email_body

        return res

    def action_send_email(self):

        active_id = self.env.context.get('active_id')
        leave = self.env['leave.request'].browse(active_id)

        mail = self.env['mail.mail'].create({
            'subject': self.subject,
            'body_html': self.body,
            'email_to': self.principal_email,
        })
        mail.send()
        leave.message_post(
            body=self.body,
            subject=self.subject
        )
        leave.state = 'submitted'

        return {'type': 'ir.actions.act_window_close'}