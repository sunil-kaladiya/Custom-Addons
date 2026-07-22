from odoo import http
from odoo.http import request
import requests
from samples.test_perf import response


class UserAPIController(http.Controller):

    @http.route('/api/user/data', type='json', auth='public', methods=['POST'])
    def create_users(self, **post):
        users = request.env['user.model'].sudo().create({
            "name": post.get("name"),
            "email": post.get("email"),
            "address": post.get("address"),
        })
        return {
            "status": "success",
            "users": users
        }

    @http.route('/api/users/data', type='json', auth='public', methods=['GET', 'POST'])
    def get_users(self):
        users = request.env['user.model'].sudo().search([])
        return [{
            'id': u.id,
            'name': u.name,
            'email': u.email,
            'address': u.address
        } for u in users]

    @http.route('/api/user/detail', type='json', auth='public', methods=['POST'])
    def get_user_detail(self, **post):
        user = request.env['user.model'].sudo().browse(post.get("user_id"))
        return {
            "success": True,
            "data": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "address": user.address
            }
        }














 # BASE_URL = "http://localhost:8018/api/users/data"
    #
    # @http.route('/api/users', type='json', auth='public', methods=['POST'], csrf=False)
    # def get_users(self):
    #     try:
    #         response = requests.get(self.BASE_URL, timeout=10)
    #         users = response.json()
    #
    #         return {
    #             "success": True,
    #             "data": [
    #                 {
    #                     "id": u.get("id"),
    #                     "name": u.get("name")
    #                 } for u in users
    #             ]
    #         }
    #
    #     except Exception as e:
    #         return {
    #             "success": False,
    #             "error": str(e)
    #         }
    #
    # @http.route('/api/user/detail', type='json', auth='public', methods=['POST'], csrf=False)
    # def get_user_detail(self, user_id):
    #     try:
    #         response = requests.get(self.BASE_URL, timeout=10)
    #
    #         users = response.json()
    #
    #         user = next((u for u in users if u['id'] == int(user_id)), None)
    #
    #         if not user:
    #             return {"success": False, "error": "User not found"}
    #
    #         return {
    #             "success": True,
    #             "data": {
    #                 "id": user.get("id"),
    #                 "name": user.get("name"),
    #                 "email": user.get("email"),
    #                 "company": user.get("company"),
    #                 "username": user.get("username"),
    #                 "phone": user.get("phone"),
    #                 "address": user.get("address"),
    #                 "zip": user.get("zip"),
    #                 "state": user.get("state"),
    #                 "country": user.get("country"),
    #                 "photo": user.get("photo"),
    #             }
    #         }
    #
    #
    #     except Exception as e:
    #         return {
    #             "success": False,
    #             "error": str(e)
    #         }


# @http.route('/get_users', type='json', auth='public')
    # def get_users(self):
    #     url = "https://fake-json-api.mock.beeceptor.com/users"
    #     response = requests.get(url)
    #     return response.json()
