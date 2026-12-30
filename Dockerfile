# Packages an already built public/. The Caddyfile comes from the Helm chart.
FROM registry.plakar.io/infrastructure/caddy:2.11.9-1

COPY public/ /srv/
