"""Site customization - automatically patch pydantic for Python 3.14 compatibility."""

# This file is automatically imported by Python on startup
# We use it to patch pydantic before anyone else imports it

import sys

if sys.version_info >= (3, 14):
    try:
        import pydantic.errors
        import pydantic.fields
        from typing import Union, get_origin, get_args
        
        # Store original method
        _original_infer = pydantic.fields.ModelField.infer
        
        @classmethod
        def _patched_infer(cls, name, value, annotation, class_validators, config):
            """Patched infer method for Python 3.14 compatibility."""
            try:
                return _original_infer(name, value, annotation, class_validators, config)
            except pydantic.errors.ConfigError as e:
                if 'unable to infer type' in str(e) and annotation is not None:
                    # Try to use the annotation
                    try:
                        field = cls(
                            name=name,
                            type_=annotation,
                            class_validators=class_validators,
                            model_config=config,
                            default=value if value is not Ellipsis else None,
                            default_factory=None if value is not Ellipsis else None,
                            required=value is Ellipsis,
                        )
                        return field
                    except:
                        pass
                raise
        
        # Apply patch
        pydantic.fields.ModelField.infer = _patched_infer
        
    except Exception:
        pass  # Silently fail if patching doesn't work
