# BackFilingRequestResult

The filings created by a back-filing request (unapproved BACK_FILING rows).


## Fields

| Field                                                           | Type                                                            | Required                                                        | Description                                                     | Example                                                         |
| --------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- |
| `created`                                                       | List[[tenanted_filing.Filing](../../models/tenanted/filing.md)] | :heavy_check_mark:                                              | The BACK_FILING filings created by this request, unapproved.    |                                                                 |
| `total_created`                                                 | *int*                                                           | :heavy_check_mark:                                              | How many filings were created.                                  | 2                                                               |