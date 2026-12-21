# BackFilingTerms

Current back-filing terms shown before a BACK_FILING approval.


## Fields

| Field                                              | Type                                               | Required                                           | Description                                        |
| -------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- |
| `id`                                               | *str*                                              | :heavy_check_mark:                                 | Identifier of the current terms version.           |
| `version`                                          | *int*                                              | :heavy_check_mark:                                 | Monotonic version number of the terms.             |
| `timeline`                                         | *str*                                              | :heavy_check_mark:                                 | Timeline copy shown to the customer.               |
| `penalties_and_interest`                           | *str*                                              | :heavy_check_mark:                                 | Penalties-and-interest copy shown to the customer. |
| `what_you_are_approving`                           | *str*                                              | :heavy_check_mark:                                 | Summary of what approving the terms commits to.    |
| `fees`                                             | *str*                                              | :heavy_check_mark:                                 | Fees copy shown to the customer.                   |
| `help_article_url`                                 | *OptionalNullable[str]*                            | :heavy_minus_sign:                                 | Link to the help article, if any.                  |
| `help_article_label`                               | *str*                                              | :heavy_check_mark:                                 | Label for the help-article link.                   |