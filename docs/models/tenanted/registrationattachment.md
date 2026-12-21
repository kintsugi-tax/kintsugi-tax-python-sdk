# RegistrationAttachment

Metadata for a file stored against a registration.


## Fields

| Field                                                                | Type                                                                 | Required                                                             | Description                                                          | Example                                                              |
| -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `id`                                                                 | *str*                                                                | :heavy_check_mark:                                                   | Kintsugi's unique identifier for the stored attachment.              |                                                                      |
| `file_name`                                                          | *str*                                                                | :heavy_check_mark:                                                   | The uploaded file's name.                                            | state-portal-confirmation.pdf                                        |
| `mime_type`                                                          | *str*                                                                | :heavy_check_mark:                                                   | The uploaded file's MIME type, as sent by the client.                | application/pdf                                                      |
| `file_size_bytes`                                                    | *int*                                                                | :heavy_check_mark:                                                   | The uploaded file's size in bytes.                                   | 20480                                                                |
| `created_at`                                                         | [date](https://docs.python.org/3/library/datetime.html#date-objects) | :heavy_check_mark:                                                   | When the attachment was stored, as an RFC-3339 UTC timestamp.        | 2026-07-28T12:00:00Z                                                 |