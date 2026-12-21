# VatReturnSection

A group of boxes on the VAT return form.


## Fields

| Field                                                                                           | Type                                                                                            | Required                                                                                        | Description                                                                                     |
| ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `section_label`                                                                                 | *str*                                                                                           | :heavy_check_mark:                                                                              | Label of the section.                                                                           |
| `boxes`                                                                                         | List[[tenanted_vatreturnbox.VatReturnBox](../../models/tenanted/vatreturnbox.md)]               | :heavy_check_mark:                                                                              | Boxes in this section.                                                                          |
| `note`                                                                                          | *OptionalNullable[str]*                                                                         | :heavy_minus_sign:                                                                              | Instruction for filing this section in the government portal. Null when the section needs none. |