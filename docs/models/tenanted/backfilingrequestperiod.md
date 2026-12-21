# BackFilingRequestPeriod

One eligible back-filing period for a registration.


## Fields

| Field                                                                        | Type                                                                         | Required                                                                     | Description                                                                  |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `start_date`                                                                 | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects) | :heavy_check_mark:                                                           | First day of the period, as YYYY-MM-DD.                                      |
| `end_date`                                                                   | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects) | :heavy_check_mark:                                                           | Last day of the period, as YYYY-MM-DD.                                       |
| `label`                                                                      | *str*                                                                        | :heavy_check_mark:                                                           | Human-readable period label.                                                 |