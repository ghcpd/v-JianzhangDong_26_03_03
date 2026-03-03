#!/usr/bin/env python
"""Python 3.14 compatibility patcher for pydantic."""

import sys

def patch_pydantic_for_py314():
    """Patch pydantic to work with Python 3.14."""
    if sys.version_info < (3, 14):
        return  # No patch needed for earlier Python versions
    
    try:
        import pydantic.errors
        import pydantic.fields
        
        # Get the original method
        original_set_default_and_type = pydantic.fields.ModelField._set_default_and_type
        
        def patched_set_default_and_type(self):
            """Handle Python 3.14 annotation evaluation changes."""
            try:
                return original_set_default_and_type(self)
            except pydantic.errors.ConfigError as e:
                # When unable to infer type, try to resolve from annotations
                if 'unable to infer type' in str(e) and self.annotation is not None:
                    from typing import get_origin, get_args
                    
                    # Try to use the annotation directly
                    annotation = self.annotation
                    
                    # Handle typing constructs
                    if hasattr(annotation, '__origin__'):
                        self.type_ = get_origin(annotation) or annotation
                        self.outer_type_ = annotation
                    else:
                        self.type_ = annotation
                        self.outer_type_ = annotation
                    
                    # If still no type, use str as fallback
                    if self.type_ is None:
                        self.type_ = str
                    
                    return
                raise
        
        # Apply the patch
        pydantic.fields.ModelField._set_default_and_type = patched_set_default_and_type
        print("[pydantic-py314] Pydantic patched for Python 3.14 compatibility", file=sys.stderr)
        
    except (ImportError, AttributeError) as e:
        print(f"[pydantic-py314] Warning: Could not patch pydantic: {e}", file=sys.stderr)


# Auto-patch on import
patch_pydantic_for_py314()
