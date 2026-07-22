
{
    'name': 'Product_Brands',
    'version': '18.0.0.0',
    'summary': '',
    'description': "",
    'depends': ['base', 'web', 'website','website_sale'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'views/product_brands.xml',
        'views/product_template.xml',

        'views/brand_template.xml',
        'views/brand_shop_filter.xml',
        'views/add_brand_pro.xml',
        'views/brand_shop.xml',

      ],
    "assets": {
        'web.assets_frontend': [
            "brand_v18/static/src/scss/img.scss",
            "brand_v18/static/src/js/brand_pro.js",
        ],
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
