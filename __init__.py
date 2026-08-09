# -*- coding: utf-8 -*-
# Website theme module. Imports the module hooks (post_init_hook) so Odoo can
# find them during install/upgrade. `from .hooks import post_init_hook` exposes
# the function at package level, which is what Odoo looks up.
from . import hooks
from .hooks import post_init_hook
