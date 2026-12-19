#!/usr/bin/python3
"""Creates an archive and distributes it to the web servers."""

import runpy
from fabric.api import env

# Load the functions written in the earlier tasks
pack_module = runpy.run_path("1-pack_web_static.py")
deploy_module = runpy.run_path("2-do_deploy_web_static.py")

make_archive = pack_module["do_pack"]
send_archive = deploy_module["do_deploy"]

# Web servers
env.hosts = ['<IP web-01>', '<IP web-02>']


def deploy():
    """Create a new archive and deploy it on the web servers."""
    new_archive = make_archive()

    if not new_archive:
        return False

    return send_archive(new_archive)
