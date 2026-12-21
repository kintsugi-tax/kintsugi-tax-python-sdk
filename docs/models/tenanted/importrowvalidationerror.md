# ImportRowValidationError

One field-level validation failure on a previewed row.


## Fields

| Field                                          | Type                                           | Required                                       | Description                                    |
| ---------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- |
| `field`                                        | *str*                                          | :heavy_check_mark:                             | Name of the CSV column that failed validation. |
| `message`                                      | *str*                                          | :heavy_check_mark:                             | Human-readable reason the value failed.        |