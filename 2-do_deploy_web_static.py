#!/usr/bin/python3
"""Sends a packed archive to the web servers and activates it."""

import os
from fabric.api import env, run, put, settings

env.hosts = ['<IP web-01>', '<IP web-02>']


def do_deploy(archive_path):
    """Deploy the given archive on every server in env.hosts."""
    if not os.path.isfile(archive_path):
        return False

    archive_file = os.path.basename(archive_path)
    release_name = os.path.splitext(archive_file)[0]
    release_dir = f'/data/web_static/releases/{release_name}/'
    tmp_archive = f'/tmp/{archive_file}'

    try:
        with settings(warn_only=True):
            # Send the archive to the server
            outcome = put(archive_path, tmp_archive)
            if outcome.failed:
                return False

            # Make the release folder
            outcome = run(f'mkdir -p {release_dir}')
            if outcome.failed:
                return False

            # Unpack the archive into the release folder
            outcome = run(f'tar -xzf {tmp_archive} -C {release_dir}')
            if outcome.failed:
                return False

            # Delete the uploaded archive
            outcome = run(f'rm {tmp_archive}')
            if outcome.failed:
                return False

            # Move the web_static contents up one level
            outcome = run(f'mv {release_dir}web_static/* {release_dir}')
            if outcome.failed:
                return False

            # Delete the empty web_static folder
            outcome = run(f'rm -rf {release_dir}web_static')
            if outcome.failed:
                return False

            # Delete the old symbolic link
            outcome = run('rm -rf /data/web_static/current')
            if outcome.failed:
                return False

            # Create the new symbolic link
            outcome = run(f'ln -s {release_dir} /data/web_static/current')
            if outcome.failed:
                return False

        print('New version deployed!')
        return True

    except Exception:
        return False
    