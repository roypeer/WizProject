

# Importing objects
from .package_with_util_B import UtilB
from .file_with_util_A import UtilA

__all__ = ["UtilA", "UtilB"]

'''
# Importing files... not used here.
from . import package_with_util_B
from . import file_with_util_A
'''

'''
# Not very good - we usually don't do - not explicit...  STARS are not good though, so import what you need above :)
# __all__ = file_with_util.__all__ + package_with_util_B.__all__

# Not very good - layered, less common :)
# __all__ = ["llm_client", "prompts"] # Our API is layered - we have the llm client and the prompts themselves :)
'''

# My Best: flat API - importing from modules,
'''
# mypackage/__init__.py
from .module_a import ClassA, ClassB
from .module_b import helper_func
from .module_c import SomeUtil
from .subpackage import UsefulThing, AnotherThing

__all__ = ["ClassA", "ClassB", "helper_func", "SomeUtil", "UsefulThing", "AnotherThing"]
'''

