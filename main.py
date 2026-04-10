from eurovalidate import Client
import os

client = Client(api_key=os.environ.get("EUROVALIDATE_API_KEY"))

# Validate a VAT number
result = client.validate_vat("NL820646660B01")
print(f"Status: {result.status}")
print(f"Company: {result.company_name}")
print(f"Confidence: {result.meta.confidence}")
print(f"Cached: {result.meta.cached}")

# Try an invalid one
invalid = client.validate_vat("DE000000000")
print(f"\nInvalid VAT: {invalid.status}")
