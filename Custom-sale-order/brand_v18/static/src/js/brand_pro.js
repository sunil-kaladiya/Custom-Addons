import publicWidget from "@web/legacy/js/public/public_widget";
import { browser } from "@web/core/browser";

publicWidget.registry.brandFilter = publicWidget.Widget.extend({
    selector: ".oe_website_sale",

    events: {
        "change .js_brand_filter": "_onBrandChange",
    },

    _onBrandChange: function (ev) {
        ev.preventDefault();

        const url = new URL(browser.location.href);

        url.searchParams.delete("brand");

        document.querySelectorAll(".js_brand_filter:checked").forEach((el) => {
            url.searchParams.append("brand", el.value);
        });

        browser.location.href = url.toString();
    },
});
