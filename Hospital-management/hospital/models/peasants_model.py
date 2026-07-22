from odoo import fields, models


class PeasantsModel(models.Model):
    _name = 'peasants.model'
    _description = "peasants"
    _rec_name = 'peasants_id'



    peasants_id = fields.Integer(string="Id", required=True)
    name = fields.Char(string="Name", required=True)
    sex = fields.Char(string="Gender",required = True)
    birth = fields.Date(string = "Date of Birth")
    image_1920 = fields.Image(string="Peasants Img" )


    report_ids= fields.Many2one(comodel_name = "report.model",string ="Report")
    lebo_ids = fields.One2many("laboratory.model", 'peasant_id', string='Leboratory')


    def peasants_cron(self):
        print("abcd")

    # def check_ref(self):
    #     check_id = self.env.ref('hospital.view_peasants_model_form')
    #     print('check id -------',check_id)
    #
    # def check_update(self):
    #     check_id = self.env['peasants.model'].browse(1)
    #     check_id.write({
    #         'report': 'anuj'
    #     })
    #
    # def check_copy(self):
    #     check_id = self.env['peasants.model'].browse(2)
    #     check_id.copy()
    #
    # def check_unlink(self):
    #     check_id = self.env['peasants.model'].browse(1)
    #     check_id.unlink()
    #
    # def check_btn(self):
    # check_id = self.env['peasants.model'].search([],2).read(["report","sex"])
    # print(check_id)

    # check_id = self.env['peasants.model'].read_group(
    #    [],
    #   ['report_ids','sex'],
    #   ['report_ids','sex']
    # )
    # print(check_id)
    ##-----exists()
    # check_id = self.env['peasants.model'].browse(2)
    # check_id.exists()
    #
    # check_id =  self.env['peasants.model'].sudo('report').search([],3)
    # print(check_id)
