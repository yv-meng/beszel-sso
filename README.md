# Beszel Server Monitor (beszel-sso)

TOS 7 Deb application (iframe / `.sock`): a TOS-authenticated gateway, access-audit portal and
webhook event bridge for Beszel.

## Integration points

- **TOS authentication**: platform `Cookie` + `X-Csrf-Token` headers required (HTTP 401 otherwise).
- **Upstream health probe**: `GET /api/status` probes the configured upstream Beszel
  `/api/health` endpoint (default `http://127.0.0.1:8090`).
- **Webhook bridge**: `POST /v2/proxy/beszel-sso/api/webhook` normalizes Beszel event payloads
  (`type`/`action` or `event` strings; `system`/`alert`/`container`/`user`/`data` blocks):
  - alerts: `alert-triggered` (high), `alert-resolved` (low), `alert-created` (medium),
    `alert-updated`/`alert-event`
  - systems: `system-down`/`system-error` (high), `system-up` (low), `system-event` (medium)
  - containers: `container-died`/`container-unhealthy` (high), `container-stopped` (medium),
    `container-started` (low), `container-event`
  - backups / users: `backup-failed` (high), `backup-completed` (low), `user-*`,
    `login-failed` (high), `login-success` (low)
- **Audit**: `GET /api/audit` records access and normalized webhook events (JSONL, 2 MB rotation).

## Build / test

```bash
python3 gateway-kit/generate.py --app=beszel-sso --name="Beszel Server Monitor" \
  --adapter=beszel --upstream=http://127.0.0.1:8090 \
  --repo=https://github.com/yv-meng/beszel-sso --version=1.0.0
python3 test_deb_local.py beszel-sso <work_dir>
```

## Runtime permissions

| Permission / path | Purpose |
|---|---|
| Unix socket `/var/api/beszel-sso.sock` | TOS platform proxy |
| `/usr/local/beszel-sso/data`, `logs` | config + audit logs |
| system user/group `beszel-sso` (created by postinst) | isolated runtime |
| Shared Folder: None | no shared folders used |
