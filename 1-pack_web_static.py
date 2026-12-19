#!/usr/bin/python3
"""Creates a .tgz archive from the contents of the web_static folder."""

import os
from datetime import datetime
from fabric.api import local, settings


def do_pack():
    """Pack web_static into the versions folder and return the path."""
    stamp = datetime.now().strftime('%Y%m%d%H%M%S')
    pack_path = f'versions/web_static_{stamp}.tgz'

    try:
        with settings(warn_only=True):
            print(f'Packing web_static to {pack_path}')

            # Make the versions folder if it is missing
            outcome = local('mkdir -p versions')
            if outcome.failed:
                return None

            # Build the archive from the web_static folder
            outcome = local(f'tar -cvzf {pack_path} web_static')
            if outcome.failed:
                return None

        size = os.path.getsize(pack_path)
        print(f'web_static packed: {pack_path} -> {size}Bytes')
        return pack_path

    except Exception:
        return None
    