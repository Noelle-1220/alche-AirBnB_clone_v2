#!/usr/bin/env bash
# Prepares a web server to serve web_static content with Nginx

# Install Nginx only when it is missing
if ! dpkg -s nginx >/dev/null 2>&1; then
    apt-get update -y
    apt-get install -y nginx
fi

# Make every needed folder
for folder in /data/web_static/releases/test /data/web_static/shared; do
    mkdir -p "$folder"
done

# Write the simple test page
page_file="/data/web_static/releases/test/index.html"
printf '%s\n' \
    '<html>' \
    '  <head>' \
    '  </head>' \
    '  <body>' \
    '    Holberton School' \
    '  </body>' \
    '</html>' > "$page_file"

# Force a fresh symbolic link every run
ln -sfn /data/web_static/releases/test /data/web_static/current

# Give /data to ubuntu (user and group), including everything inside
chown -R ubuntu:ubuntu /data

# Add the hbnb_static location once
conf_file="/etc/nginx/sites-available/default"
snippet_file="/tmp/hbnb_location.txt"

if ! grep -q "hbnb_static" "$conf_file"; then
    printf '%s\n' \
        '    location /hbnb_static/ {' \
        '        alias /data/web_static/current/;' \
        '    }' > "$snippet_file"
    sed -i "/server_name _;/r $snippet_file" "$conf_file"
    rm -f "$snippet_file"
fi

# Restart Nginx only if the configuration is valid
if nginx -t >/dev/null 2>&1; then
    service nginx restart
fi

exit 0
