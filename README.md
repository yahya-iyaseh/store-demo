# مجوهرات العربي — Store demo

Live page: `index.html` (self-contained: images, fonts and scripts are packed inside it).

## Editing

1. Edit **`src/store.html`** — the readable page source (markup, styles and the `Component` logic at the bottom).
   Shop contact details (phone, WhatsApp, email, address, hours, social links) live in the `SHOP` object at the top of the script.
2. Rebuild the bundle:

   ```sh
   python3 tools/build.py
   ```

3. Commit both `src/store.html` and `index.html`.

`tools/unpack.py` does the reverse (index.html → src/store.html) if a fresh export replaces `index.html`.

## Page links

Every page has its own address, so links can be shared and the browser Back button works:

| Page | Link |
|---|---|
| Home | `#/` |
| All jewelry / a category | `#/shop`, `#/shop/rings`, `#/shop/necklaces`, `#/shop/bracelets`, `#/shop/earrings`, `#/shop/bridal`, `#/shop/bullion` |
| Product | `#/product/p1` … `#/product/p15` |
| Gold prices | `#/prices` |
| Gold calculator / book a visit | `#/calculator`, `#/appointment` |
| About / FAQ | `#/about`, `#/faq` |
| Wishlist / checkout / account | `#/wishlist`, `#/checkout`, `#/account` |
