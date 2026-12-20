# ProductCategory

A top-level tax category and the subcategories valid under it.


## Fields

| Field                                                                                                              | Type                                                                                                               | Required                                                                                                           | Description                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| `public_product_category_enum`                                                                                     | [tenanted_publicproductcategoryenum.PublicProductCategoryEnum](../../models/tenanted/publicproductcategoryenum.md) | :heavy_check_mark:                                                                                                 | Top-level tax category for a product.                                                                              |
| `subcategories`                                                                                                    | List[[tenanted_productsubcategory.ProductSubcategory](../../models/tenanted/productsubcategory.md)]                | :heavy_check_mark:                                                                                                 | Subcategories valid under this category. Never empty.                                                              |