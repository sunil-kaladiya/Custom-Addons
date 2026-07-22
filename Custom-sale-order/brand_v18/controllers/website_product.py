from odoo import http
from odoo.http import request

import json





class Brand(http.Controller):


    @http.route('/brands', type='http', auth='public', website=True)
    def brands_page(self):
        brands = request.env['product.brand'].sudo().search([('active', '=', True)])
        return request.render('brand_v18.brand_custom',{'brands': brands})



    @http.route(['/brands/product'],type='http',auth='public',website=True)
    def brand_product(self, brand_id=None, **kw):

        if not brand_id:
            return request.redirect('/brands')
        brand = request.env['product.brand'].sudo().browse(int(brand_id))

        products = request.env['product.template'].sudo().search([('sale_ok', '=', True),('brand_id', '=', brand.id),])

        return request.render('brand_v18.brand_products',
            {
                'brand': brand,
                'products': products,
            }
        )

    # @http.route('/brand/<int:brand_id>', type='http', auth='public', website=True)
    # def brand_to_shop(self, brand_id):
    #     brand = request.env['product.brand'].sudo().browse(brand_id)
    #
    #
    #     if not brand.exists() or not brand.active:
    #         return request.redirect('/shop')
    #
    #
    #     return request.redirect('/shop?brand=%s' % brand.id)







