# RelatedTransactions

The set of transactions related to a requested transaction.


## Fields

| Field                                                                                               | Type                                                                                                | Required                                                                                            | Description                                                                                         |
| --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `items`                                                                                             | List[[tenanted_relatedtransaction.RelatedTransaction](../../models/tenanted/relatedtransaction.md)] | :heavy_minus_sign:                                                                                  | Transactions related to the requested one; empty when there are none.                               |