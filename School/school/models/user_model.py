from odoo import models, fields, api
import base64
import requests


class DemoUser(models.Model):
    _name = 'user.model'
    _description = 'User API Demo'


    name = fields.Char()
    email = fields.Char()
    address = fields.Text()
    user_select = fields.Char()
    check = fields.Char("check")


    # name = fields.Char()
    # email = fields.Char()
    # company = fields.Char()
    # phone = fields.Char()
    # address = fields.Char()
    # zip = fields.Char()
    # state = fields.Char()
    # country = fields.Char()
    # photo = fields.Image()


    # def _get_users(self):
    #     url = "https://fake-json-api.mock.beeceptor.com/users"
    #     response = requests.get(url)
    #     data = response.json()
    #
    #     return [(str(user['id']), user['name']) for user in data]

    # @api.onchange('user_select')
    # def _onchange_user_select(self):
    #     if self.user_select:
    #
    #         data = requests.get(API_URL).json()
    #
    #         user = next(
    #             (u for u in data if str(u['id']) == self.user_select),
    #             None
    #         )
    #
    #         if user:
    #             self.name = user.get('name')
    #             self.email = user.get('email')
    #             self.company = user.get('company')
    #             self.address = user.get('address')
    #             self.zip = user.get('zip')
    #             self.phone = user.get('phone')
    #             self.state = user.get('state')
    #             self.country = user.get('country')
    #
    #             image_url = user.get('photo')
    #             if image_url:
    #                 image_response = requests.get(image_url)
    #                 if image_response.status_code == 200:
    #                     self.photo = base64.b64encode(image_response.content)






    #
    # def _get_user_data(self, user_id):
    #     users = requests.get(API_URL).json()
    #     return next((u for u in users if str(u['id']) == str(user_id)), None)

    # @api.onchange('user_select')
    # def _onchange_user_select(self):
    #     if self.user_select:
    #         url = "https://fake-json-api.mock.beeceptor.com/users"
    #         data = requests.get(url).json()
    #
    #         for user in data:
    #             self.name = user['name']
    #             self.email = user['email']
    #             self.company = user['company']
    #             self.address = user['address']
    #             self.zip = user['zip']
    #             self.phone = user['phone']
    #             self.state = user['state']
    #             self.country = user['country']
    #             self.photo = user['photo']