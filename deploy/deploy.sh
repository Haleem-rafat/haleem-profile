#!/usr/bin/env bash
# Ships the site to the Framecast VPS as its own container on haleem.framecasts.com.
# Needs the `framecast` host in ~/.ssh/config.
set -euo pipefail
cd "$(dirname "$0")/.."
APP=haleem-profile
HOST=haleem.framecasts.com
REMOTE=/srv/apps/$APP

ssh framecast "mkdir -p $REMOTE/build/site && [ -f $REMOTE/compose.yml ] || sed 's/APP_NAME/$APP/g' /srv/apps/_template/compose.yml > $REMOTE/compose.yml"
rsync -az --delete deploy/Dockerfile deploy/nginx.conf framecast:$REMOTE/build/
rsync -az --delete --exclude deploy --exclude .git --exclude .gitignore --exclude README.md ./ framecast:$REMOTE/build/site/
ssh framecast "/srv/apps/bin/app-deploy $APP"

# Unlike the demos, this site should be indexed, so the site file has no noindex header
ssh framecast "cat > /srv/apps/sites/$APP.caddy" <<SITE
$HOST {
	encode zstd gzip
	reverse_proxy $APP:8080
}
SITE
ssh framecast "docker exec framecast-caddy-1 caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile"
echo "https://$HOST"
