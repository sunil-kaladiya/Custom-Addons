from odoo import http
from odoo.http import request
from odoo.addons.website_sale.controllers.main import WebsiteSale, TableCompute


class WebsiteSaleBrandFilter(WebsiteSale):

    @http.route()
    def shop(self, page=0, category=None, search='', **kwargs):

        response = super().shop(page=page, category=category, search=search, **kwargs)

        brand_id = request.params.get('brand_id')
        if not brand_id:
            return response

        try:
            brand_id = int(brand_id)
        except ValueError:
            return response

        products = response.qcontext.get('products')
        if products:
            products = products.filtered(lambda p: p.brand_id.id == brand_id)

        response.qcontext['products'] = products

        ppg = response.qcontext.get('ppg', 20)
        bins = TableCompute().process(products, ppg)

        response.qcontext['bins'] = bins

        response.qcontext['current_brand_id'] = brand_id

        return response



    @http.route()
    def shop(self, page=0, category=None, search='', **kwargs):

        response = super().shop(page=page, category=category, search=search, **kwargs)

        brand_ids = request.httprequest.args.getlist('brands')
        brand_ids = [int(b) for b in brand_ids if b.isdigit()]

        response.qcontext['selected_brands'] = brand_ids

        if brand_ids:
            products = response.qcontext['products']
            products = products.filtered(lambda p: p.brand_id.id in brand_ids)

            response.qcontext['products'] = products
            ppg = response.qcontext.get('ppg', 20)
            response.qcontext['bins'] = TableCompute().process(products, ppg)

        return response
