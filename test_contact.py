#!/usr/bin/env python
"""Test if Contact class can be created."""

from typing import Optional
from pydantic import BaseModel, AnyUrl

print('Creating Contact class...')
try:
    class Contact(BaseModel):
        name: Optional[str] = None
        url: Optional[AnyUrl] = None
    
    print('✓ Contact class created successfully!')
    print(f'  Fields: {list(Contact.__fields__.keys())}')
except Exception as e:
    print(f'✗ FAILED to create Contact class: {e}')
    import traceback
    traceback.print_exc()

# Now test importing from fastapi
print()
print('Importing from fastapi.openapi.models...')
try:
    from fastapi.openapi.models import Contact as FASTAPIContact
    print('✓ Imported successfully!')
except Exception as e:
    print(f'✗ FAILED: {e}')
    import traceback
    traceback.print_exc()
