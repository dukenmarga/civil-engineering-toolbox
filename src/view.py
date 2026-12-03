import os
from mako.lookup import TemplateLookup
from src.paths import get_base_dir

lookup = TemplateLookup(
    directories=[os.path.join(get_base_dir(), 'view')],
    strict_undefined=True,
)