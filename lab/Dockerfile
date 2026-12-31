# SPDX-License-Identifier: Apache-2.0
FROM debian@sha256:8fc23199a66929a35c183c2592c022cd5a99f07fd512fc0e1b9cee4b7329fe2c
ENV DEBIAN_FRONTEND=noninteractive
COPY deps /tmp/deps
RUN apt-get -o Acquire::Retries=3 update && apt-get satisfy -y --no-install-recommends "$(cat /tmp/deps)" && apt-get install -y --no-install-recommends postgresql-client python3-pydot python3-mock && rm -rf /var/lib/apt/lists/*
COPY odoo.deb /tmp/odoo.deb
RUN dpkg -i /tmp/odoo.deb && rm /tmp/odoo.deb
USER odoo
ENTRYPOINT ["odoo"]