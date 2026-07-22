from contextlib import nullcontext

from odoo import fields, models,api
import base64



class Result(models.Model):
    _name = 'result.model'
    _description = "result Model"
    _rec_name = "student_id"

    class_id = fields.Many2one('class.model', string="Class")
    student_id = fields.Many2one(comodel_name="students.model", string="Student")
    teacher_id = fields.Many2one(comodel_name="teachers.model", string="Teacher")
    status = fields.Selection([("pass", 'Pass'), ("fail", 'Fail')], string="Result",
                                  compute="_compute_status_marks",search="")
    result = fields.Integer('Total Marks',compute="_compute_total_marks")
    marksheet_id = fields.One2many(comodel_name='marksheet.model', inverse_name='results_id', string='Marksheet')


    @api.depends('marksheet_id')
    def _compute_total_marks(self):
        for rec in self:
            if rec.marksheet_id:
                total = 0
                for line in rec.marksheet_id:
                    total += line.sub_mark
                rec.result = total
            else:
                rec.result = 0

    def result_model_cron(self):
        print("abcd")


    @api.depends('marksheet_id')
    def _compute_status_marks(self):
        for rec in self:
            if rec.marksheet_id:
                check_pass = 'pass'
                # rec.marksheet_id.mapped('result'):
                for line in rec.marksheet_id:
                    if check_pass == 'fail':
                        continue
                    if line.result == 'fail':
                        check_pass = 'fail'
                rec.status = check_pass
            else:
                rec.status = 'pass'


    # def action_school_invoice(self):
    #     self.ensure_one()
    #     active_ids = self.ids
    #     active_model = 'result.model'
    #     context = {
    #         'active_ids': active_ids,
    #         'active_model': active_model,
    #     }
    #     return self.env.ref('school.model_result_model').with_context(context).report_action(self)


    # def action_generate_pdf_attachment(self):
    #     self.ensure_one()
    #     # get the report by name
    #     report = self.env['ir.actions.report']._get_report_from_name('school.invoice_student_result_document')
    #     pdf_content, _format = report.render_qweb_pdf([self.id])
    #     pdf_b64 = base64.b64encode(pdf_content)
    #     attachment = self.env['ir.attachment'].create({
    #         'name': f"{self.name}.pdf",
    #         'type': 'binary',
    #         'datas': pdf_b64,
    #         'mimetype': 'application/pdf',
    #         'res_model': self._name,
    #         'res_id': self.id,
    #     })
    #     return attachment

    # def check_result_pass(self):
    #     for rec in self:
    #         rec.status = "pass"
    #
    # def check_result_fail(self):
    #     for rec in self:
    #         rec.status = "fail"
    #
    # def check_result_(self):
    #     for rec in self:
    #         rec.status = "pass"







