# ExemptionCertificate

A certificate document attached to an exemption.


## Fields

| Field                                                      | Type                                                       | Required                                                   | Description                                                | Example                                                    |
| ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- |
| `id`                                                       | *str*                                                      | :heavy_check_mark:                                         | Kintsugi's unique identifier for the certificate document. |                                                            |
| `file_name`                                                | *str*                                                      | :heavy_check_mark:                                         | Name the file was uploaded under.                          | resale-certificate.pdf                                     |
| `mime_type`                                                | *str*                                                      | :heavy_check_mark:                                         | Media type of the file.                                    | application/pdf                                            |
| `file_size_bytes`                                          | *int*                                                      | :heavy_check_mark:                                         | Size of the file in bytes.                                 | 20481                                                      |