<!-- Start SDK Example Usage [usage] -->
```python
# Synchronous Example
from kintsugi_tax_platform_sdk import SDK
from kintsugi_tax_platform_sdk.models.v1 import countrycodeenum as v1_countrycodeenum


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.address_validation.search(phone="555-123-4567", street_1="1600 Amphitheatre Parkway", street_2="Building 40", city="Mountain View", county="Santa Clara", state="CA", postal_code="94043", country=v1_countrycodeenum.CountryCodeEnum.US, full_address="1600 Amphitheatre Parkway, Mountain View, CA 94043")

    # Handle response
    print(res)
```

</br>

The same SDK client can also be used to make asynchronous requests by importing asyncio.

```python
# Asynchronous Example
import asyncio
from kintsugi_tax_platform_sdk import SDK
from kintsugi_tax_platform_sdk.models.v1 import countrycodeenum as v1_countrycodeenum

async def main():

    async with SDK(
        api_key_header="<YOUR_API_KEY_HERE>",
    ) as sdk:

        res = await sdk.address_validation.search_async(phone="555-123-4567", street_1="1600 Amphitheatre Parkway", street_2="Building 40", city="Mountain View", county="Santa Clara", state="CA", postal_code="94043", country=v1_countrycodeenum.CountryCodeEnum.US, full_address="1600 Amphitheatre Parkway, Mountain View, CA 94043")

        # Handle response
        print(res)

asyncio.run(main())
```
<!-- End SDK Example Usage [usage] -->